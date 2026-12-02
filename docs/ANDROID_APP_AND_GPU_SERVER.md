# تشغيل Mostafa AI على سيرفر GPU

## ما الذي أصبح جاهزًا؟
- `web/`: واجهة عربية قابلة للتثبيت كتطبيق ويب (PWA).
- `inference/server.py`: API يحمل Qwen3.5-4B-Base مع LoRA adapter ويرد على `POST /api/chat`.
- `Dockerfile.inference`: صورة تشغيل أولية لسيرفر CUDA.

## المتطلبات
- سيرفر Linux عليه NVIDIA GPU وNVIDIA Container Toolkit.
- ذاكرة GPU مناسبة لتحميل نموذج 4B مع الـ adapter. لا يوجد ضمان أن كل GPU مجاني أو صغير سيكفي.
- ملف `mostafa-ai-lora.zip` الذي تم تنزيله من إصدار GitHub. هذا الملف هو adapter فقط وليس النموذج الأساسي.

## تجهيز ملفات النموذج
انقل ملف ZIP إلى السيرفر، ثم فكّه بحيث يصبح المسار النهائي مثل:
`/models/mostafa-ai-lora/adapter_config.json`
ويجب أن يحتوي المجلد أيضًا على `adapter_model.safetensors` وملفات tokenizer/processor التي جاءت داخل الحزمة.

## البناء والتشغيل
من جذر المستودع:

```bash
docker build -f Dockerfile.inference -t mostafa-ai-inference .
docker run --rm --gpus all \
  -p 8000:8000 \
  -v /absolute/path/to/mostafa-ai-lora:/models/mostafa-ai-lora:ro \
  -e ADAPTER_PATH=/models/mostafa-ai-lora \
  mostafa-ai-inference
```

افتح `https://YOUR-HOST/api/health` بعد نشره. يجب أن تكون `model_loaded` مساوية لـ `true`.
واجهة المحادثة على جذر نفس النطاق. لا تضع مفاتيح سرية داخل ملفات الواجهة أو GitHub.

## اختبار API
أرسل طلب POST إلى `/api/chat` مع JSON:
```json
{"message":"أهلاً يا مصطفى","history":[]}
```
الرد المتوقع يحتوي على حقل `reply`. جودة الرد تعتمد على النموذج والـ adapter، ويجب تقييمها عمليًا.

## تنبيهات مهمة
- Vercel Functions وحدها ليست مكانًا لتشغيل نموذج 4B على GPU. نحتاج خدمة GPU مستقلة، ثم نربط التطبيق بها أو نستضيف الواجهة والـ API معًا على نفس GPU host.
- لا تنشر السيرفر للعامة دون حماية مناسبة وحدود للطلبات.
- لا تشارك GitHub token أو أي مفتاح استضافة داخل المحادثة أو داخل التطبيق.
- لا يوجد APK نهائي في هذه المرحلة؛ هذه أول نسخة من واجهة الويب وAPI. بعد تشغيلها واختبارها، يمكن تغليفها كتطبيق Android.
