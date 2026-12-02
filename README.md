# Mostafa AI

مشروع تخصيص نموذج ذكاء اصطناعي باسم **Mostafa AI** باستخدام Qwen3.5-4B-Base مع LoRA adapter.

## الحالة الحالية
- تم تشغيل تدريب LoRA على Kaggle GPU بنجاح، وتم حفظ الحزمة `mostafa-ai-lora.zip` في GitHub Release وتنزيلها.
- الحزمة Adapter وليست نموذجًا مستقلًا؛ يلزم تحميل النموذج الأساسي `Qwen/Qwen3.5-4B-Base` معها عند الاستدلال.
- أُضيفت واجهة محادثة عربية للويب في `web/`.
- أُضيف API للاستدلال على GPU في `inference/server.py` وملف `Dockerfile.inference`.
- لم يتم بعد نشر سيرفر GPU أو إنشاء APK نهائي.

## تشغيل التطبيق
راجع دليل [تشغيل تطبيق Android وسيرفر GPU](docs/ANDROID_APP_AND_GPU_SERVER.md) لمعرفة المتطلبات وخطوات تشغيل الواجهة وAPI.

## التدريب
راجع [دليل التدريب والإصدار](docs/TRAINING_AND_RELEASE.md) وملفات `scripts/`. لا يلزم إعادة التدريب لتشغيل النسخة الحالية.

## ملاحظات تقنية
- مجلد `zoka/` وملفا `train.py` و`chat.py` يمثلون نموذجًا تجريبيًا صغيرًا قديمًا، وليسوا نموذج Qwen المدرب.
- التدريب كان LoRA fine-tuning على نموذج أساسي موجود، وليس تدريب نموذج أساس من الصفر.
- يلزم GPU مناسب لتشغيل نموذج 4B. التابلت يستخدم واجهة التطبيق فقط.
- لا تضع مفاتيح API أو GitHub tokens أو بيانات خاصة في المستودع.

## روابط
- المستودع: https://github.com/rty247931-alt/zoka-ai
- النموذج الأساسي: https://huggingface.co/Qwen/Qwen3.5-4B-Base
