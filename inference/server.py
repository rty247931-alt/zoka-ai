"""FastAPI inference server for Mostafa AI (Qwen base + LoRA adapter)."""
import os
from contextlib import asynccontextmanager

import torch
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from peft import PeftModel
from transformers import AutoModelForImageTextToText, AutoProcessor
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

BASE_MODEL = os.getenv("BASE_MODEL", "Qwen/Qwen3.5-4B-Base")
ADAPTER_PATH = os.getenv("ADAPTER_PATH", "/models/mostafa-ai-lora")
MAX_NEW_TOKENS = int(os.getenv("MAX_NEW_TOKENS", "384"))

@asynccontextmanager
async def lifespan(app: FastAPI):
    if not torch.cuda.is_available():
        raise RuntimeError("A CUDA GPU is required for this 4B model server.")
    dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
    processor = AutoProcessor.from_pretrained(BASE_MODEL, trust_remote_code=True)
    base = AutoModelForImageTextToText.from_pretrained(
        BASE_MODEL, torch_dtype=dtype, device_map="auto", trust_remote_code=True
    )
    model = PeftModel.from_pretrained(base, ADAPTER_PATH)
    model.eval()
    app.state.processor = processor
    app.state.model = model
    yield
    del app.state.model
    del app.state.processor
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

app = FastAPI(title="Mostafa AI API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in os.getenv("CORS_ORIGINS", "https://rty247931-alt.github.io,capacitor://localhost,http://localhost,https://localhost").split(",") if origin.strip()],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=8000)
    history: list[dict] = Field(default_factory=list, max_length=20)

class ChatResponse(BaseModel):
    reply: str

@app.get("/api/health")
def health():
    return {"status": "ok", "model_loaded": hasattr(app.state, "model")}

@app.post("/api/chat", response_model=ChatResponse)
def chat(body: ChatRequest):
    if not hasattr(app.state, "model"):
        raise HTTPException(status_code=503, detail="Model is not ready.")
    messages = []
    for item in body.history[-20:]:
        role = item.get("role")
        content = item.get("content")
        if role in ("user", "assistant") and isinstance(content, str) and content.strip():
            messages.append({"role": role, "content": content[:8000]})
    messages.append({"role": "user", "content": body.message})
    processor = app.state.processor
    model = app.state.model
    inputs = processor.apply_chat_template(
        messages, add_generation_prompt=True, tokenize=True,
        return_dict=True, return_tensors="pt"
    ).to(model.device)
    input_length = inputs["input_ids"].shape[-1]
    try:
        with torch.inference_mode():
            output = model.generate(
                **inputs,
                max_new_tokens=MAX_NEW_TOKENS,
                do_sample=True,
                temperature=0.7,
                top_p=0.9,
                pad_token_id=processor.tokenizer.eos_token_id,
            )
        reply = processor.decode(output[0][input_length:], skip_special_tokens=True).strip()
        return ChatResponse(reply=reply or "لم أتمكن من صياغة رد. جرّب السؤال مرة أخرى.")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Generation failed: {type(exc).__name__}")

app.mount("/", StaticFiles(directory="web", html=True), name="web")
