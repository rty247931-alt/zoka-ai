"""Check whether the current machine is suitable for a QLoRA smoke test."""
import importlib
import platform
import sys

def main():
    print("Mostafa AI training preflight")
    print(f"Python: {sys.version.split()[0]}")
    print(f"Platform: {platform.platform()}")
    missing = []
    for name in ("torch", "transformers", "datasets", "peft", "accelerate"):
        try:
            module = importlib.import_module(name)
            print(f"{name}: {getattr(module, '__version__', 'installed')}")
        except Exception as exc:
            missing.append(name)
            print(f"{name}: IMPORT FAILED ({type(exc).__name__}: {exc})")
    try:
        import torch
        if torch.cuda.is_available():
            props = torch.cuda.get_device_properties(0)
            print(f"CUDA: available ({torch.version.cuda})")
            print(f"GPU: {props.name}")
            print(f"GPU memory: {props.total_memory / (1024 ** 3):.1f} GiB")
            print(f"BF16 supported: {torch.cuda.is_bf16_supported()}")
        else:
            print("CUDA: unavailable. A cloud GPU is required for practical fine-tuning.")
    except Exception as exc:
        print(f"Hardware check failed: {type(exc).__name__}: {exc}")
    if missing:
        raise SystemExit("Preflight failed: install training dependencies and resolve import errors.")
    print("Preflight complete. This does not prove the selected model can load.")

if __name__ == "__main__":
    main()
