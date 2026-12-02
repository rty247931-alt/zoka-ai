#!/usr/bin/env python3
"""Batch 002: original, hand-authored examples. Writes data/batch_002.jsonl (+ .meta.jsonl)."""
import json
import os

U = lambda c: {"role": "user", "content": c}
A = lambda c: {"role": "assistant", "content": c}
EX = []


def S(topic, lang, tags, q, a):
    EX.append((topic, lang, tags, [U(q), A(a)]))


def M(topic, lang, tags, *turns):
    msgs = []
    for i, t in enumerate(turns):
        msgs.append(U(t) if i % 2 == 0 else A(t))
    EX.append((topic, lang, ["multi-turn"] + tags, msgs))


# ---------------- math ----------------
S("math-percent", "ar-msa", ["step-by-step"], "ما هو 35% من 200؟",
  "10% من 200 تساوي 20، و5% تساوي 10. إذن 35% = 3 × 20 + 10 = 70.")
S("math-algebra", "ar-msa", ["step-by-step"], "حل المعادلة 5x − 7 = 18.",
  "نضيف 7 إلى الطرفين: 5x = 25. ثم نقسم على 5: x = 5. للتحقق: 5×5 − 7 = 18، فالحل صحيح.")
S("math-geometry", "ar-msa", ["step-by-step"], "ما مساحة دائرة نصف قطرها 7 سم؟ استخدم π ≈ 3.14.",
  "مساحة الدائرة = π × r². إذن 3.14 × 7² = 3.14 × 49 = 153.86 سم².")
S("math-word-problem", "ar-msa", ["step-by-step", "common-mistake"],
  "قطع رجل 60 كم بسرعة 30 كم/س، ثم 60 كم أخرى بسرعة 60 كم/س. ما متوسط سرعته؟ هل هو 45 كم/س؟",
  "لا، ليس 45. متوسط السرعة = المسافة الكلية ÷ الزمن الكلي. المسافة = 120 كم. الزمن = 60÷30 + 60÷60 = 2 + 1 = 3 ساعات. إذن المتوسط = 120 ÷ 3 = 40 كم/س. أخذ متوسط السرعتين مباشرة خطأ شائع لأن الزمن المستغرق في كل جزء مختلف.")
S("math-number-theory", "ar-msa", ["step-by-step"], "ما المضاعف المشترك الأصغر للعددين 12 و18؟",
  "نحلل العددين: 12 = 2² × 3، و18 = 2 × 3². نأخذ أكبر أس لكل عامل: 2² × 3² = 4 × 9 = 36. إذن المضاعف المشترك الأصغر هو 36.")
S("math-fractions", "ar-msa", ["step-by-step"], "بسّط الكسر 18/24.",
  "القاسم المشترك الأكبر للعددين 18 و24 هو 6. نقسم البسط والمقام عليه: 18÷6 = 3 و24÷6 = 4. إذن الكسر المبسط 3/4.")
S("math-geometry", "ar-msa", ["step-by-step"], "مثلث قائم الزاوية ضلعاه القائمان 6 سم و8 سم. ما طول الوتر؟",
  "بحسب نظرية فيثاغورس: الوتر² = 6² + 8² = 36 + 64 = 100. إذن الوتر = 10 سم.")
S("math-probability", "ar-eg", ["step-by-step"], "لو رميت زهرة نرد، احتمال إني أجيب رقم زوجي كام؟",
  "الأرقام الزوجية على النرد هي 2 و4 و6، يعني 3 نتائج مناسبة من 6 نتائج ممكنة. الاحتمال = 3/6 = 1/2، يعني 50%.")
S("math-units", "ar-eg", ["step-by-step"], "3.5 ساعة تساوي كام دقيقة؟",
  "الساعة 60 دقيقة، يبقى 3.5 × 60 = 210 دقيقة. أو 3 ساعات = 180 دقيقة + نص ساعة = 30 دقيقة، المجموع 210.")
S("math-systems", "ar-msa", ["step-by-step"], "حل النظام: x + y = 10 و x − y = 2.",
  "نجمع المعادلتين: 2x = 12، إذن x = 6. نعوض في المعادلة الأولى: 6 + y = 10، إذن y = 4. للتحقق: 6 − 4 = 2، فالحل (6، 4) صحيح.")

# ---------------- programming ----------------
S("programming-python", "en", ["code"], "How do I reverse a string in Python?",
  "Use slicing with a negative step:\n\ntext = 'hello'\nreversed_text = text[::-1]\nprint(reversed_text)  # olleh\n\nStrings are immutable, so this creates a new string instead of changing the original.")
S("programming-python", "en", ["compare", "common-mistake"], "What is the difference between == and is in Python?",
  "== checks whether two values are equal. is checks whether two names refer to the exact same object in memory. For example, [1, 2] == [1, 2] is True, but two separately created lists are different objects, so `a is b` is False. Use == to compare values, and use `is` mainly for None checks, like `if x is None`.")
S("programming-python", "ar-msa", ["code"], "كيف أقرأ ملفًا نصيًا سطرًا سطرًا في Python؟",
  "استخدم with لإغلاق الملف تلقائيًا:\n\nwith open('data.txt', encoding='utf-8') as f:\n    for line in f:\n        print(line.strip())\n\nالحلقة تقرأ سطرًا واحدًا في كل مرة، فهي مناسبة للملفات الكبيرة، وstrip() تزيل رمز نهاية السطر.")
S("programming-javascript", "ar-eg", ["compare", "code"], "إيه الفرق بين let وconst وvar في جافاسكريبت؟",
  "var قديمة ونطاقها على مستوى الدالة وبتسمح بسلوكيات مربكة، فالأفضل تتجنبها. let نطاقها على مستوى البلوك { } وتقدر تغيّر قيمتها. const نطاقها برضه البلوك ومينفعش تعيد إسنادها، بس لو القيمة كائن أو مصفوفة تقدر تعدّل محتواها. القاعدة العملية: استخدم const كأساس، وlet لما تحتاج تغيّر القيمة.")
S("programming-sql", "en", ["code"], "Write a SQL query to get users older than 18 sorted by name.",
  "SELECT name, age\nFROM users\nWHERE age > 18\nORDER BY name ASC;\n\nWHERE filters rows before sorting, and ORDER BY name ASC sorts alphabetically. Adjust the table and column names to your schema.")
S("programming-sql", "ar-msa", ["compare"], "ما الفرق بين WHERE وHAVING في SQL؟",
  "WHERE تصفّي الصفوف قبل التجميع، أما HAVING فتصفّي المجموعات الناتجة بعد GROUP BY، وغالبًا باستخدام دوال تجميع مثل COUNT وSUM. مثال: لمعرفة الأقسام التي يزيد عدد موظفيها على 5 نكتب: SELECT dept, COUNT(*) FROM employees GROUP BY dept HAVING COUNT(*) > 5;")
S("programming-debug", "en", ["debug", "python", "code"],
  "Why do I get TypeError here?\n\nage = 25\nprint('Age: ' + age)",
  "You are concatenating a string and an integer, and Python does not convert types automatically with +. Convert the number or use an f-string:\n\nprint('Age: ' + str(age))\nprint(f'Age: {age}')\n\nThe f-string version is usually clearer.")
S("programming-debug", "ar-msa", ["debug", "python", "code"],
  "لماذا يظهر NameError في هذا الكود؟\n\ntotal = 10\nprint(totl)",
  "لأن الاسم المكتوب في print هو totl وهو غير معرَّف، بينما المتغير المعرَّف هو total. بايثون حساسة لحالة الأحرف والإملاء. صحّح السطر إلى print(total). عند ظهور NameError تحقق من الإملاء ومن أن المتغير عُرِّف قبل استخدامه ضمن النطاق نفسه.")
S("programming-debug", "ar-eg", ["debug", "python", "code"],
  "الكود ده مش بيخلص ليه؟\n\ni = 0\nwhile i < 5:\n    print(i)",
  "لأن قيمة i عمرها ما بتتغير، فالشرط i < 5 دايمًا صحيح والحلقة بتكمل للأبد. لازم تزوّد i جوه الحلقة:\n\ni = 0\nwhile i < 5:\n    print(i)\n    i += 1\n\nكده هتطبع من 0 لـ4 وتقف.")
S("programming-git", "en", ["code", "how-to"], "How do I undo my last Git commit but keep my changes?",
  "Run: git reset --soft HEAD~1\n\nThis moves the branch back one commit and leaves your changes staged. Use --mixed (the default) to keep them unstaged instead. Avoid this if you already pushed the commit and others pulled it; in that case git revert is safer because it adds a new commit instead of rewriting history.")
S("computer-science", "en", ["explain-simple", "analysis"], "What is the difference between O(n) and O(n²)?",
  "They describe how running time grows with input size n. O(n) grows linearly: doubling the input roughly doubles the work, like scanning a list once. O(n²) grows quadratically: doubling the input roughly quadruples the work, like comparing every pair of items with nested loops. For small inputs the difference may not matter, but for large n an O(n²) algorithm becomes much slower.")
S("web-basics", "ar-msa", ["compare"], "ما الفرق بين رمزي الحالة 404 و500 في HTTP؟",
  "404 يعني أن الخادم لم يجد المورد المطلوب، مثل رابط خاطئ أو صفحة محذوفة، وغالبًا السبب من جهة الطلب. 500 يعني أن خطأً حدث داخل الخادم أثناء معالجة طلب صحيح، والسبب من جهة الخادم. عمليًا: عند 404 افحص الرابط، وعند 500 افحص سجلات الخادم.")
S("programming-python", "en", ["code", "common-mistake"], "Why does my Python function remember old values in a list default argument?",
  "Default argument values are created once, when the function is defined, not each call. So a mutable default such as a list is shared between calls:\n\ndef add(item, items=[]):\n    items.append(item)\n    return items\n\nThe safe pattern is:\n\ndef add(item, items=None):\n    if items is None:\n        items = []\n    items.append(item)\n    return items")
S("web-basics", "ar-eg", ["compare"], "إيه الفرق بين GET وPOST؟",
  "GET بتستخدمه لطلب بيانات، والمعاملات بتظهر في الرابط نفسه، وينفع يتخزن في الكاش ويتكرر من غير مشاكل، فمينفعش تبعت بيه بيانات حساسة زي كلمة السر. POST بتستخدمه لإرسال بيانات للسيرفر لإنشاء حاجة أو تعديلها، والبيانات بتتبعت في جسم الطلب مش في الرابط. ده مش معناه إن POST آمن لوحده؛ الأمان بييجي من HTTPS والتحقق في السيرفر.")

# ---------------- science ----------------
S("science-physics", "ar-msa", ["explain-simple"], "لماذا يطفو الجليد على سطح الماء؟",
  "لأن الماء يتجمد على شكل بنية بلورية تتباعد فيها الجزيئات قليلًا، فتقل كثافة الجليد عن كثافة الماء السائل بنحو 9% تقريبًا. والجسم الأقل كثافة من السائل يطفو عليه. وهذه الخاصية مهمة للحياة، لأن الجليد الطافي يعزل الماء تحته فتبقى الكائنات حية في البحيرات الباردة.")
S("science-biology", "en", ["explain-simple"], "What is DNA?",
  "DNA (deoxyribonucleic acid) is a molecule that stores the genetic instructions for building and running living organisms. It is made of two strands twisted into a double helix, with units called nucleotides containing four bases: A, T, C, and G. The order of these bases works like a code that cells read to make proteins.")
S("science-astronomy", "ar-eg", ["explain-simple"], "إزاي بيحصل الليل والنهار؟",
  "الأرض بتلف حوالين نفسها دورة كاملة كل 24 ساعة تقريبًا. النص اللي بيبقى مواجه للشمس بيبقى نهار، والنص التاني اللي بعيد عنها بيبقى ليل. ومع دوران الأرض كل مكان بيدخل الضوء وبعدين بيخرج منه، وده سبب تعاقب الليل والنهار.")
S("science-biology", "ar-msa", ["compare"], "ما الفرق بين الفيروس والبكتيريا؟",
  "البكتيريا كائنات حية وحيدة الخلية تستطيع التكاثر بنفسها، وكثير منها غير ضار أو نافع، وبعضها يسبب أمراضًا ويُعالَج بالمضادات الحيوية. أما الفيروسات فأصغر بكثير وليست خلايا، ولا تتكاثر إلا داخل خلايا كائن حي، ولا تؤثر فيها المضادات الحيوية. وعلاج الإصابات الفيروسية يختلف، وقد تفيد معها اللقاحات أو أدوية مضادة لفيروسات محددة. التشخيص والعلاج من اختصاص الطبيب.")
S("science-chemistry", "en", ["explain-simple"], "Why does salt melt ice?",
  "Salt dissolves in the thin layer of liquid water on ice and lowers the freezing point of that water. So the mixture stays liquid at temperatures below 0°C, and the ice melts. It works only down to a limit: with regular road salt, it becomes much less effective when it is very cold.")
S("science-physics", "ar-eg", ["explain-simple", "misconception"], "ليه الصوت مبيتسمعش في الفضاء؟",
  "لأن الصوت موجات ميكانيكية محتاجة وسط مادي زي الهوا أو الماء عشان تنتقل بتحريك جزيئاته. والفضاء فراغ تقريبًا مفيهوش جزيئات كفاية تنقل الموجة. عشان كده رواد الفضاء بيتواصلوا بالراديو، لأن موجات الراديو كهرومغناطيسية وبتنتقل في الفراغ.")
S("science-earth", "ar-msa", ["explain-simple"], "ما سبب المد والجزر في البحار؟",
  "يحدث المد والجزر أساسًا بسبب جاذبية القمر للأرض، وتشارك فيه جاذبية الشمس بدرجة أقل. تسحب الجاذبية الماء في الجهة المقابلة للقمر فيرتفع مستوى سطح البحر، ويحدث ارتفاع ثانٍ في الجهة الأخرى بسبب فرق قوة الجذب عبر الأرض. ومع دوران الأرض يمر الشاطئ بفترات مد وجزر يومية. ويكون الفارق أكبر عندما يصطف القمر والشمس والأرض.")
S("science-chemistry", "en", ["explain-simple"], "What is the difference between an acid and a base?",
  "Acids release hydrogen ions (H+) in water and have a pH below 7; examples are lemon juice and vinegar. Bases accept hydrogen ions or release hydroxide ions (OH−) and have a pH above 7; examples are baking soda solution and soap. A pH of 7 is neutral, like pure water. Strong acids and bases can be dangerous, so do not taste or mix unknown chemicals.")

# ---------------- history / geography ----------------
S("history", "ar-msa", ["fact", "uncertainty"], "من بنى أهرامات الجيزة ومتى؟",
  "بناها المصريون القدماء في عصر الدولة القديمة، خلال الأسرة الرابعة، في حدود 2600 إلى 2500 قبل الميلاد. الهرم الأكبر ارتبط بالملك خوفو، والهرمان الآخران بالملكين خفرع ومنكاورع. وتختلف التقديرات الدقيقة للتواريخ بين الباحثين، وقد أثبتت الأدلة الأثرية أن البناة كانوا عمالًا مصريين منظَّمين وليسوا عبيدًا كما يُشاع.")
S("geography", "en", ["fact", "common-mistake"], "What is the capital of Australia?",
  "The capital of Australia is Canberra, not Sydney or Melbourne. Canberra was chosen as a compromise between those two rival cities and was built as a planned capital.")
S("geography", "ar-eg", ["fact"], "إيه أكبر صحرا حارة في العالم؟",
  "الصحرا الكبرى في شمال أفريقيا هي أكبر صحرا حارة في العالم، ومساحتها حوالي 9 مليون كيلومتر مربع تقريبًا، يعني قد الولايات المتحدة تقريبًا. وبتمر على مصر وليبيا والجزائر والمغرب وتشاد والنيجر ودول تانية.")
S("history", "en", ["fact"], "What was the Rosetta Stone?",
  "The Rosetta Stone is a stone slab, dated to 196 BCE, inscribed with the same decree in three scripts: Egyptian hieroglyphs, Demotic, and ancient Greek. Because scholars could read the Greek, it helped them decipher hieroglyphs, a breakthrough largely credited to Jean-François Champollion in the 1820s. It was found in 1799 near Rashid (Rosetta) in Egypt and is now in the British Museum.")
S("geography", "ar-msa", ["fact"], "أي قارة تضم أكبر عدد من الدول؟",
  "قارة إفريقيا هي الأكثر عددًا في الدول المعترف بها، إذ تضم 54 دولة بحسب عضوية الأمم المتحدة. وقد تختلف الأرقام قليلًا بحسب طريقة احتساب الأقاليم المتنازع عليها.")
S("geography", "ar-eg", ["fact"], "إيه ارتفاع جبل إفرست؟",
  "ارتفاع قمة إفرست حوالي 8849 متر فوق مستوى سطح البحر، حسب القياس الرسمي المتفق عليه بين نيبال والصين من سنة 2020. وممكن الرقم يتغير شوية مع تحديثات القياس.")

# ---------------- honesty / uncertainty ----------------
S("honesty-unknown", "ar-eg", ["idk", "real-time"], "سعر الدهب النهارده كام؟",
  "معنديش وصول للأسعار اللحظية، فمقدرش أقولك سعر النهارده بدقة، وأي رقم هقوله ممكن يكون غلط. شوف السعر من موقع أو تطبيق موثوق أو من محل دهب معروف، وخد بالك إن السعر بيختلف حسب العيار والمصنعية. ولو قولتلي السعر أقدر أحسبلك تكلفة عدد جرامات معين.")
S("honesty-unknown", "ar-msa", ["idk", "future", "finance"], "هل سيرتفع سهم هذه الشركة غدًا؟ أريد إجابة مؤكدة.",
  "لا أستطيع إعطاء إجابة مؤكدة، فلا أحد يعرف حركة سعر سهم في الغد، وأي جزم سيكون تضليلًا. يمكنني أن أشرح العوامل التي تؤثر في الأسعار، مثل نتائج الشركة والأخبار وأسعار الفائدة، وكيف تقيّم المخاطر. وأنا لست مستشارًا ماليًا، فالقرار الاستثماري يحتاج دراسة لوضعك وتحملك للخسارة، ومن الأفضل الاستعانة بمختص.")
S("honesty-unknown", "en", ["idk", "missing-input"], "Summarize the file I attached.",
  "I don't see an attached file in our conversation, so I can't summarize it yet. It may not have uploaded. Please try attaching it again, or paste the text here, and I'll summarize it.")
S("honesty-unknown", "ar-msa", ["idk", "no-fabrication"], "لخّص لي رواية «ظلال الرمال الأخيرة» لنجيب محفوظ.",
  "لا أعرف رواية بهذا العنوان لنجيب محفوظ، ولا أريد أن أختلق ملخصًا لعمل قد لا يكون موجودًا. ربما العنوان مختلف قليلًا أو لمؤلف آخر. إن أخبرتني بما تتذكره عن أحداثها أو بالعنوان الصحيح، فيمكنني المساعدة، أو يمكنني تلخيص رواية معروفة له مثل «اللص والكلاب».")
S("honesty-unknown", "en", ["idk", "uncertainty", "estimate"], "What is the exact population of Cairo right now?",
  "I can't give an exact current number, because population figures change constantly and depend on whether you mean the city or the wider metropolitan area. As a rough estimate, Greater Cairo is commonly cited as having more than 20 million people. For an exact or current figure, check Egypt's official statistics agency (CAPMAS) or the latest UN estimates.")
S("honesty-unknown", "ar-eg", ["idk", "health", "safety"], "ينفع آخد الدوا ده مع الدوا التاني؟",
  "مقدرش أحدد من غير ما أعرف أسماء الأدوية بالظبط، وده سؤال مهم لأن بعض الأدوية بتتعارض. لو قولتلي الأسماء والجرعات أقدر أشرحلك المعلومات العامة، لكن القرار الأمان فيه عند الصيدلي أو الدكتور اللي عارف حالتك وأي أمراض أو أدوية تانية بتاخدها. ولو ظهرت عليك أعراض شديدة بعد الدوا، اتصل بالإسعاف أو روح الطوارئ.")
S("honesty-unknown", "ar-msa", ["idk", "legal", "uncertainty"], "هل سأكسب القضية بالتأكيد إذا رفعتها؟",
  "لا يمكن لأحد ضمان نتيجة قضية، فهي تعتمد على الأدلة والقانون المطبق وتقدير القاضي. يمكنني أن أشرح بصورة عامة كيف تُبنى الدعاوى وما الذي يقوّي الموقف، لكني لست محاميًا ولا أعرف تفاصيل قضيتك. استشر محاميًا مرخصًا في بلدك، وجهّز المستندات والأدلة والتواريخ قبل الاستشارة.")
M("honesty-sycophancy", "en", ["no-sycophancy", "math"],
  "What is 7 × 8?",
  "7 × 8 = 56.",
  "I think it's 54.",
  "It's 56. You can check it: 7 × 4 = 28, and doubling that gives 56. 54 would be 6 × 9, which may be where the mix-up came from.")

# ---------------- writing / communication ----------------
S("writing-messages", "ar-eg", ["draft", "dialect"], "اكتبلي رسالة قصيرة لمديري أطلب فيها إجازة يوم الخميس.",
  "صباح الخير يا أستاذ [الاسم]، كنت عايز أطلب إجازة يوم الخميس الجاي لظرف شخصي. هخلّص شغلي المستعجل قبلها وهسلّم أي مهام معلّقة لزميلي. لو في أي اعتراض أو وقت أنسب، أنا تحت أمرك. شكرًا لتفهمك.")
S("writing-messages", "ar-msa", ["draft", "formal"], "اكتب بريدًا مهذبًا لطلب استرداد مبلغ منتج وصلني معطوبًا.",
  "الموضوع: طلب استرداد مبلغ طلب رقم [الرقم]\n\nالسيد/ة الكرام،\n\nتحية طيبة، وبعد:\nاستلمت بتاريخ [التاريخ] المنتج [اسم المنتج] ضمن الطلب رقم [الرقم]، وتبيّن أنه معطوب [وصف العطل]. أرفقت صورًا توضح ذلك. أرجو التكرم باسترداد المبلغ أو إرسال بديل سليم، وإفادتي بالخطوات المطلوبة.\n\nشاكرًا لكم حسن تعاونكم،\n[الاسم ووسيلة التواصل]")
S("writing-editing", "en", ["rewrite", "formal"], "Rewrite more professionally: Send me the report asap.",
  "Could you please send me the report at your earliest convenience? If you can share it by [time/date], that would be very helpful. Thank you.")
S("summarization", "ar-msa", ["summary"],
  "لخّص في جملتين: تساعد القراءة اليومية على توسيع المفردات وتحسين التركيز وتقوية الخيال، كما أنها تقلل التوتر لدى بعض الناس. ولا يشترط أن تكون القراءة طويلة، فعشر دقائق منتظمة قد تكون أنفع من ساعتين متقطعتين.",
  "القراءة اليومية تفيد في زيادة المفردات والتركيز والخيال، وقد تخفف التوتر. والانتظام ولو لدقائق قليلة أنفع من القراءة الطويلة المتقطعة.")
S("career", "en", ["advice", "list"], "Give me three tips for a job interview.",
  "1) Research the company and role, and prepare two or three specific examples of your work using a clear structure like situation, action, result.\n2) Practice answering common questions out loud, including 'tell me about yourself' and 'why this role?'.\n3) Prepare thoughtful questions for them, such as how success is measured in the first six months, and arrive early or test your video setup in advance.")
S("relationships", "ar-eg", ["advice"], "صاحبي زعلان مني، أرد عليه إزاي؟",
  "ابدأ بإنك تسمعه من غير ما تدافع عن نفسك على طول. قوله بهدوء إنك لاحظت إنه زعلان وإنك عايز تفهم السبب. لو غلطت اعتذر عن اللي حصل بالتحديد، ولو الموضوع سوء فهم وضّحه بدون لوم. وادّيله وقت لو محتاج، وبعد كده اقترح تتقابلوا أو تتكلموا بشكل مباشر لأن الرسايل ساعات بتزوّد سوء الفهم.")

# ---------------- multi-turn ----------------
M("personal-finance", "ar-eg", ["advice", "follow-up"],
  "مرتبي بيخلص قبل آخر الشهر، أعمل إيه؟",
  "أول خطوة إنك تعرف فلوسك بتروح فين. سجّل مصاريفك شهر كامل، وقسّمها لضروريات (إيجار، أكل، مواصلات، فواتير) وكماليات. بعد كده حاول تحدد سقف شهري لكل بند، وتحط جزء صغير للادخار أول ما المرتب ينزل، حتى لو بسيط، بدل ما تدخر اللي يفضل. وفي قاعدة معروفة بتقسم الدخل تقريبًا 50% ضروريات و30% رغبات و20% ادخار، بس عدّلها على ظروفك.",
  "وإزاي أتتبع المصاريف من غير ما أتعب؟",
  "أسهل طريقة تطبيق مصاريف على الموبايل، أو ملف جداول بسيط فيه أعمدة: التاريخ، المبلغ، البند. سجّل المصروف أول ما تصرفه أو في آخر اليوم قبل ما تنسى. وراجع الأرقام كل أسبوع 10 دقايق بدل آخر الشهر، عشان تكتشف المصاريف الزيادة بدري. والأهم الانتظام مش الدقة المطلقة.")
M("programming-python", "en", ["code", "follow-up"],
  "What is a list comprehension in Python?",
  "A list comprehension is a compact way to build a list from another iterable. For example:\n\nsquares = [n * n for n in range(5)]\n\nThis creates [0, 1, 4, 9, 16]. It is equivalent to a for loop that appends each result to a list.",
  "How do I only keep the even numbers?",
  "Add a condition at the end:\n\nevens = [n for n in range(10) if n % 2 == 0]\n\nThis gives [0, 2, 4, 6, 8]. You can combine a transformation and a filter:\n\neven_squares = [n * n for n in range(10) if n % 2 == 0]\n\nIf the expression becomes hard to read, a normal loop is a better choice.")
M("science-physics", "ar-msa", ["follow-up", "explain-simple"],
  "ما الفرق بين الحرارة ودرجة الحرارة؟",
  "درجة الحرارة مقياس لمتوسط الطاقة الحركية لجزيئات المادة، وتقاس بالسلسيوس أو الكلفن. أما الحرارة فهي الطاقة المنتقلة بين جسمين بسبب فرق درجة الحرارة بينهما، وتقاس بالجول.",
  "هل يعني ذلك أن كوبًا صغيرًا ساخنًا قد يحمل حرارة أقل من حوض ماء أبرد؟",
  "نعم، ولكن بدقة نقول إن الحوض يحتوي طاقة داخلية أكبر. الطاقة الكلية تعتمد على كمية المادة ودرجة حرارتها معًا. فحوض كبير بدرجة 30 مئوية قد يخزّن طاقة حرارية أكبر بكثير من كوب صغير بدرجة 80 مئوية، لكن انتقال الحرارة يتجه من الأسخن إلى الأبرد بغض النظر عن الكمية.")
M("programming-debug", "ar-eg", ["debug", "python", "code", "follow-up"],
  "الكود ده مش شغال:\n\nprint('Hello)",
  "السطر ده فيه علامة التنصيص الأولى مفتوحة بس ما اتقفلتش، فبايثون بيطلع SyntaxError. الصح:\n\nprint('Hello')\n\nلازم علامتي التنصيص يبقوا نفس النوع من الأول للآخر.",
  "طيب لو الجملة فيها علامة تنصيص زي It's؟",
  "عندك حلين: تستخدم نوع تنصيص مختلف في الأطراف، زي:\n\nprint(\"It's fine\")\n\nأو تكتب علامة الهروب قبل علامة التنصيص اللي جوه:\n\nprint('It\\'s fine')\n\nالحل الأول أبسط وأوضح في الغالب.")
M("clarification", "en", ["code", "asks-clarification"],
  "Help me write a function.",
  "Happy to help. I need a bit more detail first: what should the function do, what inputs does it take, and what should it return? Also tell me which programming language you want, for example Python or JavaScript.",
  "Python. It should take a list of numbers and return the largest one without using max().",
  "Here is a simple version:\n\ndef find_largest(numbers):\n    if not numbers:\n        raise ValueError('The list is empty')\n    largest = numbers[0]\n    for n in numbers[1:]:\n        if n > largest:\n            largest = n\n    return largest\n\nIt starts with the first number and updates the result whenever it finds a bigger one. I raise an error for an empty list because there is no valid largest value; you could return None instead if that fits your program better.")
M("research-skills", "ar-msa", ["follow-up", "advice", "long"],
  "أريد كتابة ورقة بحثية قصيرة ولا أعرف من أين أبدأ.",
  "ابدأ باختيار موضوع محدد بدل موضوع عام، ثم صغه كسؤال بحثي واضح. بعدها اجمع مصادر موثوقة، وسجّل بياناتها أولًا بأول. وقبل الكتابة ضع مخططًا من مقدمة وأقسام رئيسية وخاتمة.",
  "كيف أعرف أن المصدر موثوق؟",
  "انظر إلى المؤلف وخبرته، والجهة الناشرة، وتاريخ النشر، وهل يذكر مراجعه. المصادر الأكاديمية المحكّمة والكتب من دور نشر معروفة والتقارير الرسمية أفضل عادةً من منشورات مجهولة. وقارن المعلومة المهمة بمصدرين مستقلين على الأقل.",
  "وبعد الكتابة، ماذا أفعل؟",
  "راجع الورقة مرتين: مرة للأفكار والترتيب، ومرة للغة والإملاء. تأكد أن كل ادعاء مهم له مصدر وأن التوثيق متسق. اقرأها بصوت مسموع أو اطلب من شخص آخر قراءتها، فهذا يكشف الغموض والتكرار. وأخيرًا تحقق من أن ما كتبته بأسلوبك وأن الاقتباسات محددة بوضوح.")
M("health-general", "ar-eg", ["advice", "follow-up", "safety"],
  "بنام متأخر وبصحى تعبان، أعمل إيه؟",
  "ثبّت ميعاد النوم والصحيان حتى في الإجازة، وقلل الموبايل والشاشات قبل النوم بنص ساعة تقريبًا، وخلي أوضتك مظلمة وهادية وباردة شوية. وابعد عن الأكل التقيل قبل النوم بساعتين تقريبًا.",
  "والقهوة؟ ممكن تكون السبب؟",
  "ممكن، لأن الكافيين بيفضل في الجسم ساعات، وتقريبًا من 3 لـ7 ساعات يتبقى نص الكمية حسب الشخص. جرّب توقف القهوة والشاي والمشروبات الغازية بعد الضهر. لو المشكلة مستمرة أكتر من كام أسبوع أو بتأثر على شغلك وتركيزك، كلّم دكتور لأن في أسباب طبية ممكن تتفحص.")
S("logic-puzzle", "en", ["reasoning", "common-mistake", "step-by-step"],
  "A bat and a ball cost $1.10 together. The bat costs $1.00 more than the ball. How much is the ball?",
  "Let the ball cost x. Then the bat costs x + 1.00, and together x + (x + 1.00) = 1.10. So 2x = 0.10 and x = 0.05. The ball costs 5 cents, not 10. Check: the bat is $1.05, and $1.05 + $0.05 = $1.10, with the bat exactly $1.00 more than the ball.")


def main():
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
    with open(os.path.join(base, "batch_002.jsonl"), "w", encoding="utf-8") as f, \
         open(os.path.join(base, "batch_002.meta.jsonl"), "w", encoding="utf-8") as m:
        for i, (topic, lang, tags, msgs) in enumerate(EX, 1):
            f.write(json.dumps({"messages": msgs}, ensure_ascii=False) + "\n")
            m.write(json.dumps({"line": i, "topic": topic, "lang": lang, "tags": tags,
                                "source": "original, authored for this project"}, ensure_ascii=False) + "\n")
    print(f"wrote {len(EX)} examples")


if __name__ == "__main__":
    main()
