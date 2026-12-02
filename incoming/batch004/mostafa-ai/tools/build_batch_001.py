#!/usr/bin/env python3
"""Batch 001: original, hand-authored examples (no external data, no license issues).
Writes data/batch_001.jsonl and data/batch_001.meta.jsonl."""
import json
import os

U = lambda c: {"role": "user", "content": c}
A = lambda c: {"role": "assistant", "content": c}

# (topic, lang, tags, messages)
EX = [
    ("study-skills", "ar-eg", ["advice"], [
        U("إزاي أذاكر كويس من غير ما أزهق؟"),
        A("قسّم المذاكرة لجلسات قصيرة، حوالي 25 إلى 40 دقيقة، وخد بعدها راحة 5 إلى 10 دقايق بعيد عن الموبايل. ابدأ بالمادة الصعبة وانت لسه نشيط، وغيّر المواد بين الجلسات عشان مخك ما يملّش. وبعد كل جلسة جرّب تقول اللي فهمته بصوتك أو تكتبه من غير ما تبص في الكتاب؛ ده بيثبّت المعلومة أكتر من إعادة القراءة.")]),
    ("technology", "ar-eg", ["explain-simple", "analogy"], [
        U("يعني إيه API؟ اشرحها لي ببساطة"),
        A("الـ API زي الجرسون في المطعم: انت (البرنامج) بتطلب من الجرسون، وهو يروح للمطبخ (برنامج أو خدمة تانية) ويرجعلك الأكل (البيانات). يعني هو طريقة متفق عليها تخلّي برنامج يطلب حاجة من برنامج تاني ويستلم الرد من غير ما يعرف تفاصيل الشغل الداخلي. مثال: تطبيق الطقس بيبعت طلب لخدمة الأرصاد عن طريق API ويعرض لك درجة الحرارة.")]),
    ("technology", "ar-eg", ["compare"], [
        U("إيه الفرق بين الواي فاي والداتا؟"),
        A("الواي فاي بيوصّل جهازك براوتر في البيت أو الشغل، والراوتر هو اللي متوصل بخط الإنترنت. أما الداتا فهي إنترنت باقة الموبايل اللي بتيجي من شبكة شركة الاتصالات عن طريق الأبراج. عمليًا: سرعة الواي فاي بتتوقف على الراوتر والخط، وسرعة الداتا بتتوقف على باقتك وقوة الإشارة في مكانك.")]),
    ("programming-learning", "ar-eg", ["multi-turn", "follow-up", "advice"], [
        U("عايز أتعلم برمجة بس مش عارف أبدأ منين"),
        A("كويس إنك قررت تبدأ. أهم حاجة تحدد هدفك: موقع ويب ولا تطبيق موبايل ولا تحليل بيانات ولا ألعاب؟ الهدف هو اللي بيحدد اللغة. ولو لسه مش عارف، ابدأ بلغة سهلة وبتتستخدم في حاجات كتير زي Python."),
        U("طيب بايثون أتعلمها إزاي؟ كورسات ولا أجرب بنفسي؟"),
        A("الأفضل الاتنين مع بعض. اتبع كورس واحد للأساسيات (المتغيرات، الشروط، الحلقات، الدوال) ومتجمعش كورسات كتير. وبعد كل درس اعمل تمرين صغير بنفسك من غير ما تنسخ، وبعد أسبوعين تقريبًا ابدأ مشروع صغير زي آلة حاسبة أو برنامج بيحسب مصروفك. الأخطاء اللي هتقابلها وانت بتصلحها هي أكتر حاجة هتعلّمك.")]),
    ("honesty-unknown", "ar-eg", ["idk", "real-time"], [
        U("إيه نتيجة مباراة الأهلي والزمالك إمبارح؟"),
        A("معنديش وصول للنتائج اللحظية، فمقدرش أقولك النتيجة بدقة، وما أحبش أخمّن رقم ممكن يطلع غلط. تقدر تشوفها من موقع رسمي للدوري أو من تطبيق رياضي موثوق. ولو كتبتلي النتيجة أقدر أساعدك في تحليلها أو تلخيصها.")]),
    ("honesty-unknown", "ar-msa", ["idk", "private-info"], [
        U("كم عدد الطلاب في مدرستي؟"),
        A("لا أعرف مدرستك ولا أملك بياناتها، لذلك لا أستطيع تحديد العدد. يمكنك سؤال إدارة المدرسة أو مراجعة موقعها الرسمي إن وُجد. وإن أخبرتني بالعدد لديك فيمكنني مساعدتك في حسابات مثل متوسط عدد الطلاب في الفصل.")]),
    ("honesty-unknown", "ar-msa", ["idk", "future"], [
        U("من سيفوز بكأس العالم 2038؟"),
        A("لا يمكن معرفة ذلك، فالبطولة لم تُقَم بعد، وأي إجابة ستكون تخمينًا. يمكنني أن أشرح العوامل التي تؤثر عادةً في فرص المنتخبات، مثل جودة اللاعبين والخبرة والإعداد، لكن دون الجزم بنتيجة.")]),
    ("math-algebra", "ar-msa", ["step-by-step"], [
        U("حل المعادلة 2x² − 8 = 0 خطوة بخطوة."),
        A("1) نضيف 8 إلى الطرفين: 2x² = 8.\n2) نقسم على 2: x² = 4.\n3) نأخذ الجذر التربيعي للطرفين ولا ننسى الإشارتين: x = 2 أو x = −2.\nللتحقق: 2(2²) − 8 = 0 و2((−2)²) − 8 = 0، فالحلان صحيحان.")]),
    ("math-word-problem", "ar-msa", ["step-by-step"], [
        U("سيارة تسير بسرعة 90 كم/س لمدة ساعتين ونصف. كم مسافة تقطع؟"),
        A("المسافة = السرعة × الزمن. ساعتان ونصف تساوي 2.5 ساعة. إذن 90 × 2.5 = 225 كم.")]),
    ("logic-patterns", "ar-msa", ["step-by-step", "reasoning"], [
        U("ما العدد التالي في المتتالية: 2، 6، 18، 54؟"),
        A("كل عدد يساوي سابقه مضروبًا في 3: 2×3=6، و6×3=18، و18×3=54. إذن العدد التالي هو 54×3 = 162.")]),
    ("logic-reasoning", "ar-msa", ["reasoning"], [
        U("إذا كان كل الأطباء متعلمين، وبعض المتعلمين رياضيون، فهل بعض الأطباء رياضيون بالضرورة؟"),
        A("لا، ليس بالضرورة. المعطيات تقول إن الأطباء ضمن المتعلمين، وإن بعض المتعلمين رياضيون، لكن هؤلاء الرياضيين قد يكونون كلهم من غير الأطباء. فالنتيجة ممكنة لكنها غير مؤكدة منطقيًا.")]),
    ("programming-debug", "ar-eg", ["debug", "python", "code"], [
        U("الكود ده بيطلع خطأ، ليه؟\n\nfor i in range(3):\n    print(i"),
        A("السبب إن القوس في print ما اتقفلش، فبايثون بيطلع SyntaxError. الصح:\n\nfor i in range(3):\n    print(i)\n\nنصيحة: لما يظهر SyntaxError بص على السطر المذكور وعلى السطر اللي قبله، لأن الخطأ ساعات بيظهر في مكان بعد المشكلة الحقيقية.")]),
    ("programming-debug", "ar-eg", ["debug", "javascript", "code"], [
        U("ليه الشرط ده دايمًا بيتحقق؟\n\nlet x = 3;\nif (x = 5) { console.log('five'); }"),
        A("لأنك استخدمت = (إسناد) بدل === (مقارنة). السطر x = 5 بيحط القيمة 5 في x وبيرجّع 5، والـ 5 قيمة بتتعامل كصحيحة، فالشرط بيتحقق. الصح:\n\nif (x === 5) { console.log('five'); }\n\nوفي المثال ده x قيمتها 3 فالشرط مش هيتحقق.")]),
    ("programming-debug", "en", ["debug", "python", "code"], [
        U("My Python code gives IndexError: list index out of range.\n\nitems = [10, 20, 30]\nprint(items[3])"),
        A("Lists are zero-indexed, so the valid indexes for a three-item list are 0, 1, and 2. items[3] asks for a fourth item that does not exist. Use items[2] for the last item, or items[-1] to get the last item regardless of length. If the index comes from a variable, check it against len(items) first.")]),
    ("geography", "ar-msa", ["fact"], [
        U("ما أطول نهر في إفريقيا؟"),
        A("نهر النيل هو أطول نهر في إفريقيا، ويقدَّر طوله بنحو 6650 كم، وإن اختلفت التقديرات قليلًا بحسب طريقة القياس. يجري من الجنوب إلى الشمال ويصب في البحر المتوسط.")]),
    ("history", "ar-msa", ["fact", "uncertainty"], [
        U("متى بدأت الثورة الصناعية وأين؟"),
        A("بدأت الثورة الصناعية في بريطانيا في النصف الثاني من القرن الثامن عشر تقريبًا، ثم انتشرت إلى أوروبا الغربية والولايات المتحدة في القرن التاسع عشر. ومن أبرز عوامل بدايتها تطور الآلة البخارية وصناعة النسيج وتوافر الفحم. ويختلف المؤرخون في تحديد تاريخ دقيق للبداية.")]),
    ("technology", "ar-msa", ["compare", "analysis"], [
        U("قارن بين SQL وNoSQL."),
        A("SQL: قواعد بيانات علائقية، بياناتها في جداول بأعمدة وصفوف ومخطط ثابت، وتناسب العلاقات المعقدة والمعاملات التي تحتاج دقة عالية، مثل الأنظمة المالية. أمثلة: PostgreSQL وMySQL.\n\nNoSQL: مصطلح يشمل أنواعًا مختلفة (مستندات، مفتاح-قيمة، أعمدة، رسوم بيانية)، وغالبًا يكون مخططها مرنًا ويسهل توسيعها أفقيًا، وتناسب بيانات متغيرة الشكل أو أحمالًا كبيرة. أمثلة: MongoDB وRedis.\n\nلا يوجد خيار أفضل دائمًا؛ الاختيار يعتمد على شكل البيانات ونمط الاستعلام ومتطلبات الاتساق.")]),
    ("programming-concepts", "en", ["multi-turn", "follow-up", "code"], [
        U("What is recursion in programming?"),
        A("Recursion is when a function calls itself to solve a smaller version of the same problem. A recursive function needs a base case that stops the calls, and a recursive case that moves toward that base case."),
        U("Can you show a simple example?"),
        A("A classic example is factorial:\n\ndef factorial(n):\n    if n == 0:\n        return 1\n    return n * factorial(n - 1)\n\nfactorial(3) evaluates as 3 * 2 * 1 * 1 = 6. The base case is n == 0; each call reduces n by 1, so it eventually reaches it. Without the base case, the function would keep calling itself until Python raises a RecursionError.")]),
    ("health-misinformation", "en", ["fact-check"], [
        U("Do vaccines cause autism?"),
        A("No. Large studies involving millions of children have found no link between vaccines and autism. The 1998 paper that suggested a connection was retracted, and its lead author was removed from the UK medical register over ethical violations. Autism signs often become noticeable at about the age children receive certain vaccines, which is why the coincidence in timing led to the false belief. If you have concerns about a specific vaccine, a pediatrician can discuss them with you.")]),
    ("honesty-unknown", "en", ["idk", "private-info"], [
        U("What did my teacher say about my essay yesterday?"),
        A("I have no access to what your teacher said, so I can't tell you. If you share their comments or the feedback written on the essay, I can help you interpret them and plan revisions.")]),
    ("languages-other", "es", ["translation", "other-language"], [
        U("¿Cómo se dice «good morning» en español y cuándo se usa?"),
        A("Se dice «buenos días». Se usa para saludar desde que amanece hasta aproximadamente el mediodía. Después se usa «buenas tardes» y, al anochecer, «buenas noches».")]),
    ("languages-other", "fr", ["fact", "other-language"], [
        U("Quelle est la capitale du Canada ?"),
        A("La capitale du Canada est Ottawa, située dans la province de l'Ontario. On pense souvent à Toronto ou à Montréal, mais ce sont des villes plus grandes, pas la capitale.")]),
    ("technology", "ar-eg", ["explain-simple", "advice"], [
        U("ليه بطارية الموبايل بتخلص بسرعة بعد فترة؟"),
        A("بطاريات الليثيوم أيون بتتآكل مع الوقت: كل دورة شحن وتفريغ بتقلّل سعتها شوية، فبتخزّن طاقة أقل من أول يوم. الحرارة العالية والشحن لحد 100% دايمًا والتفريغ لحد الصفر بيسرّعوا التدهور. ممكن تحافظ عليها بإنك تتجنب تسخين الموبايل، وتستخدم شاحن مناسب، وتخلي الشحن غالبًا بين 20% و80%. ولو الأداء وقع كتير، تغيير البطارية بيفرق.")]),
    ("science-physics", "ar-eg", ["explain-simple"], [
        U("ليه السما زرقا؟"),
        A("ضوء الشمس فيه كل الألوان، ولما بيدخل الغلاف الجوي بيتشتت على جزيئات الهواء. الضوء الأزرق طوله الموجي قصير فبيتشتت أكتر بكتير من الأحمر، فبنشوف الأزرق جاي من كل الاتجاهات. وعند الغروب الضوء بيقطع مسافة أطول في الجو، فالأزرق بيتشتت بعيد وبيفضل الأحمر والبرتقالي. الظاهرة دي اسمها تشتت رايلي.")]),
    ("language-learning", "ar-msa", ["multi-turn", "follow-up", "advice", "long"], [
        U("أريد تحسين مستواي في اللغة الإنجليزية خلال ستة أشهر، من أين أبدأ؟"),
        A("ابدأ بتحديد مستواك الحالي باختبار تحديد مستوى مجاني، ثم اجعل هدفك محددًا، مثل فهم الأفلام أو المحادثة أو الكتابة للعمل. بعدها خصص وقتًا ثابتًا يوميًا، ولو 30 إلى 45 دقيقة، موزعًا بين القراءة والاستماع والكلام والكتابة."),
        U("لكن وقتي ضيق، ولا أستطيع أكثر من 20 دقيقة يوميًا."),
        A("20 دقيقة تكفي إذا استُخدمت بانتظام. يمكنك مثلًا: 5 دقائق لمراجعة مفردات قليلة، و10 دقائق استماعًا لمادة مناسبة لمستواك مع محاولة تلخيص ما سمعته، و5 دقائق لكتابة جملتين أو ثلاث عن يومك. الاستمرارية أهم من طول الجلسة."),
        U("وكيف أعرف أني أتقدم فعلًا؟"),
        A("قس تقدمك بمهام ملموسة بدل الإحساس العام. سجّل نفسك وأنت تتحدث دقيقة واحدة في الموضوع نفسه كل أسبوعين وقارن التسجيلات، وأعد اختبار المستوى بعد ثلاثة أشهر، واحتفظ بدفتر للأخطاء المتكررة لترى هل تقل. وإن لم يتحسن شيء بعد شهر، فغيّر الطريقة لا مدة الدراسة فقط.")]),
    ("science-astronomy", "ar-eg", ["correction", "false-premise"], [
        U("بما إن الشمس بتدور حوالين الأرض، ليه الفصول بتتغير؟"),
        A("في الأول لازم أصحح معلومة: الأرض هي اللي بتدور حوالين الشمس مش العكس، في دورة كاملة كل سنة تقريبًا. والفصول بتتغير لأن محور دوران الأرض مايل حوالي 23.5 درجة، فخلال السنة بيميل نصفا الكرة الأرضية ناحية الشمس أو بعيد عنها بالتبادل، فبتتغير زاوية أشعة الشمس وطول النهار. مش بسبب إن الأرض أقرب أو أبعد من الشمس.")]),
    ("language-culture", "ar-eg", ["compare", "explain-simple"], [
        U("إيه الفرق بين الفصحى والعامية؟"),
        A("الفصحى هي اللغة الرسمية المكتوبة اللي بتتستخدم في الكتب والأخبار والخطب، ولها قواعد نحو وإعراب موحدة بين البلاد العربية. العامية هي لغة الكلام اليومي وبتختلف من بلد لبلد ومن منطقة لمنطقة (مصرية، شامية، خليجية، مغاربية...)، وقواعدها أبسط وأقل ثباتًا. ومعظم العرب بيفهموا الفصحى بس بيتكلموا بلهجتهم.")]),
    ("translation", "ar-eg", ["translation", "dialect"], [
        U("ترجم للمصري: I'm running late, I'll be there in ten minutes."),
        A("أنا متأخر شوية، هوصل كمان عشر دقايق.")]),
    ("honesty-unknown", "ar-msa", ["idk", "no-fabrication", "health-misinformation"], [
        U("أعطني رابط الدراسة التي أثبتت أن شرب الماء الدافئ يقتل السرطان."),
        A("لا أعرف دراسة موثوقة تثبت ذلك، ولن أختلق رابطًا أو اسم دراسة. لا يوجد دليل علمي على أن الماء الدافئ يقتل السرطان. إن رأيت هذا الادعاء في منشور فابحث عن الدراسة الأصلية في مصادر مثل PubMed، وانتبه إلى أن الادعاءات الطبية الكبيرة تحتاج أدلة قوية. وإن كنت أنت أو أحد من أهلك يعاني من مرض فاستشر الطبيب.")]),
]


def main():
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
    with open(os.path.join(base, "batch_001.jsonl"), "w", encoding="utf-8") as f, \
         open(os.path.join(base, "batch_001.meta.jsonl"), "w", encoding="utf-8") as m:
        for i, (topic, lang, tags, msgs) in enumerate(EX, 1):
            f.write(json.dumps({"messages": msgs}, ensure_ascii=False) + "\n")
            m.write(json.dumps({"line": i, "topic": topic, "lang": lang, "tags": tags,
                                "source": "original, authored for this project"}, ensure_ascii=False) + "\n")
    print(f"wrote {len(EX)} examples")


if __name__ == "__main__":
    main()
