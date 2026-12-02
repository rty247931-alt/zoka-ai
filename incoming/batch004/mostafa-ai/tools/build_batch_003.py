#!/usr/bin/env python3
"""Batch 003: programming-focused, original hand-authored examples.
Writes data/batch_003.jsonl (+ .meta.jsonl)."""
import json
import os

U = lambda c: {"role": "user", "content": c}
A = lambda c: {"role": "assistant", "content": c}
EX = []


def S(topic, lang, tags, q, a):
    EX.append((topic, lang, tags, [U(q), A(a)]))


def M(topic, lang, tags, *turns):
    msgs = [U(t) if i % 2 == 0 else A(t) for i, t in enumerate(turns)]
    EX.append((topic, lang, ["multi-turn"] + tags, msgs))


# ---------------- Python ----------------
S("programming-python", "en", ["code"], "How do I loop over keys and values of a dictionary in Python?",
  "Use items():\n\nprices = {'apple': 3, 'banana': 2}\nfor name, price in prices.items():\n    print(name, price)\n\nLooping directly over the dictionary gives only keys, and prices.values() gives only values.")
S("programming-python", "ar-msa", ["code", "error-handling"], "كيف أتعامل مع قسمة على صفر وإدخال غير رقمي في Python؟",
  "استخدم try/except مع أنواع الاستثناء المحددة:\n\ntry:\n    x = int(input('أدخل رقمًا: '))\n    print(10 / x)\nexcept ZeroDivisionError:\n    print('لا يمكن القسمة على صفر')\nexcept ValueError:\n    print('الرجاء إدخال رقم صحيح')\n\nتجنب except: الفارغة لأنها تخفي أخطاء أخرى غير متوقعة.")
S("programming-python", "ar-eg", ["compare", "code"], "إيه الفرق بين list وset في بايثون؟ وإزاي أشيل التكرار؟",
  "الـ list مرتبة وبتسمح بالتكرار وبتقدر توصل لعنصر بالمكان بتاعه. الـ set مفيهاش تكرار ومش بتحافظ على ترتيب بالمعنى اللي يعتمد عليه، وبتفحص وجود عنصر بسرعة. لو عايز تشيل التكرار:\n\nitems = [3, 1, 3, 2, 1]\nunique = list(set(items))  # من غير ضمان الترتيب\nordered = list(dict.fromkeys(items))  # [3, 1, 2] وبيحافظ على الترتيب")
S("programming-python", "en", ["code", "explain-simple"], "What are *args and **kwargs in Python?",
  "*args collects extra positional arguments into a tuple, and **kwargs collects extra keyword arguments into a dictionary:\n\ndef show(*args, **kwargs):\n    print(args)\n    print(kwargs)\n\nshow(1, 2, name='Sam')\n# (1, 2)\n# {'name': 'Sam'}\n\nThe names args and kwargs are conventions; the stars are what matter. They are useful for flexible functions and wrappers.")
S("programming-tools", "en", ["how-to", "python"], "How do I create and use a Python virtual environment?",
  "From your project folder:\n\npython -m venv .venv\n\nActivate it:\n- macOS/Linux: source .venv/bin/activate\n- Windows: .venv\\Scripts\\activate\n\nThen install packages with pip install requests. Packages go only into that environment, which keeps projects from conflicting. Run deactivate when you are done. Add .venv to .gitignore, and use pip freeze > requirements.txt to record dependencies.")
S("programming-python", "en", ["code"], "How do I sort a list of dictionaries by a key in Python?",
  "Use sorted() with a key function:\n\nusers = [{'name': 'Ana', 'age': 31}, {'name': 'Omar', 'age': 25}]\nby_age = sorted(users, key=lambda u: u['age'])\n\nAdd reverse=True for descending order. list.sort() does the same but modifies the list in place instead of returning a new one.")
S("programming-python", "ar-msa", ["code"], "كيف أعرض عددًا عشريًا بمنزلتين عشريتين في Python؟",
  "استخدم تنسيق f-string:\n\nprice = 3.14159\nprint(f'{price:.2f}')  # 3.14\n\nالجزء .2f يعني عددًا عشريًا بمنزلتين بعد الفاصلة، مع التقريب. ويمكن استخدام round(price, 2) لكنه يعيد رقمًا وليس نصًا منسقًا.")
S("programming-oop", "ar-eg", ["code", "explain-simple"], "إزاي أعمل كلاس في بايثون؟",
  "الكلاس قالب بتعمل منه كائنات. مثال:\n\nclass Student:\n    def __init__(self, name, grade):\n        self.name = name\n        self.grade = grade\n\n    def info(self):\n        return f'{self.name}: {self.grade}'\n\ns = Student('Ali', 90)\nprint(s.info())  # Ali: 90\n\nالدالة __init__ بتتنفذ أول ما تعمل كائن جديد، وself بتشير للكائن نفسه.")
S("programming-python", "en", ["code"], "How do I read a JSON file in Python?",
  "Use the built-in json module:\n\nimport json\n\nwith open('data.json', encoding='utf-8') as f:\n    data = json.load(f)\n\nprint(data['name'])\n\njson.load reads from a file object, while json.loads parses a string. If the file is malformed, json.JSONDecodeError is raised.")
S("programming-debug", "en", ["debug", "python", "code", "common-mistake"],
  "Why does this skip items?\n\nnums = [2, 4, 6, 8]\nfor n in nums:\n    if n % 2 == 0:\n        nums.remove(n)\nprint(nums)",
  "You are changing the list while iterating over it. After removing 2, the remaining items shift left, and the loop moves on to the next index, so it skips 4. The result is [4, 8], not []. Build a new list instead:\n\nnums = [n for n in nums if n % 2 != 0]\n\nor iterate over a copy: for n in nums[:].")
S("programming-debug", "ar-msa", ["debug", "python", "code"],
  "لماذا يظهر KeyError؟\n\ndata = {'name': 'Sara'}\nprint(data['age'])",
  "لأن المفتاح 'age' غير موجود في القاموس. يمكنك استخدام get مع قيمة افتراضية:\n\nprint(data.get('age', 0))\n\nأو التحقق أولًا:\n\nif 'age' in data:\n    print(data['age'])\n\nاستخدم الوصول المباشر بالأقواس عندما يكون غياب المفتاح خطأً حقيقيًا تريد أن يظهر.")
S("programming-python", "en", ["code", "explain-simple"], "What is a generator in Python and why use one?",
  "A generator produces values one at a time instead of building a full list in memory. A function becomes a generator when it uses yield:\n\ndef count_up(n):\n    for i in range(n):\n        yield i\n\nYou can also write generator expressions: sum(i * i for i in range(1_000_000)). They are useful for large data or streams because they use little memory, but you can only iterate over them once.")
S("programming-python", "en", ["code", "advanced"], "Can you show a simple Python decorator that measures execution time?",
  "Yes:\n\nimport time\nfrom functools import wraps\n\ndef timer(func):\n    @wraps(func)\n    def wrapper(*args, **kwargs):\n        start = time.perf_counter()\n        result = func(*args, **kwargs)\n        print(f'{func.__name__} took {time.perf_counter() - start:.4f}s')\n        return result\n    return wrapper\n\n@timer\ndef work():\n    sum(range(1_000_000))\n\nwork()\n\nThe decorator wraps the function, and @wraps keeps the original name and docstring.")

# ---------------- JavaScript ----------------
S("programming-javascript", "en", ["code", "async"], "How do I fetch data with async/await and handle errors in JavaScript?",
  "async function getUser(id) {\n  try {\n    const res = await fetch(`/api/users/${id}`);\n    if (!res.ok) throw new Error(`HTTP ${res.status}`);\n    return await res.json();\n  } catch (err) {\n    console.error('Request failed:', err);\n    return null;\n  }\n}\n\nNote that fetch only rejects on network failures, so you must check res.ok yourself for HTTP errors like 404 or 500.")
S("programming-javascript", "ar-eg", ["compare", "code"], "إيه الفرق بين == و=== في جافاسكريبت؟",
  "== بتقارن بعد ما تحوّل الأنواع لو مختلفة، فمثلًا 5 == '5' بترجع true. أما === بتقارن القيمة والنوع من غير تحويل، فـ 5 === '5' بترجع false. عشان كده الأفضل تستخدم === في أغلب الحالات عشان تتجنب نتايج مفاجئة.")
S("programming-javascript", "en", ["explain-simple", "code"], "What is a closure in JavaScript?",
  "A closure is a function that remembers the variables from the scope where it was created, even after that outer function has finished.\n\nfunction makeCounter() {\n  let count = 0;\n  return () => ++count;\n}\n\nconst next = makeCounter();\nnext(); // 1\nnext(); // 2\n\nThe returned function keeps access to count, which is not reachable from outside. Closures are used for private state and callbacks.")
S("programming-javascript", "ar-msa", ["code"], "اشرح map وfilter وreduce في جافاسكريبت بمثال.",
  "const nums = [1, 2, 3, 4];\n\nconst doubled = nums.map(n => n * 2);        // [2, 4, 6, 8]\nconst evens = nums.filter(n => n % 2 === 0); // [2, 4]\nconst sum = nums.reduce((acc, n) => acc + n, 0); // 10\n\nmap تحوّل كل عنصر وتعيد مصفوفة بالطول نفسه، وfilter تُبقي العناصر التي تحقق شرطًا، وreduce تجمع المصفوفة في قيمة واحدة. ولا تعدّل أي منها المصفوفة الأصلية.")
S("programming-debug", "ar-eg", ["debug", "javascript", "code"],
  "ليه بيطلع Cannot read properties of undefined (reading 'name')؟\n\nconst user = {};\nconsole.log(user.profile.name);",
  "لأن user.profile مش موجود (undefined)، وانت بتحاول تقرا name من حاجة undefined. استخدم optional chaining:\n\nconsole.log(user.profile?.name);\n\nدي بترجع undefined من غير ما تضرب خطأ. ولو عايز قيمة افتراضية:\n\nconsole.log(user.profile?.name ?? 'مجهول');")
S("programming-javascript", "en", ["code", "advanced"], "How do I implement debounce in JavaScript?",
  "function debounce(fn, delay) {\n  let timer;\n  return (...args) => {\n    clearTimeout(timer);\n    timer = setTimeout(() => fn(...args), delay);\n  };\n}\n\nconst onSearch = debounce(query => console.log(query), 300);\n\nEach call cancels the previous timer, so fn runs only after the user has stopped triggering the event for 300 ms. It is commonly used for search boxes and window resize handlers.")

# ---------------- web: HTML/CSS/React ----------------
S("programming-css", "ar-eg", ["code", "how-to"], "إزاي أوسّط عنصر في نص الصفحة بـ CSS؟",
  "أسهل طريقة بـ flexbox على العنصر الأب:\n\n.parent {\n  display: flex;\n  justify-content: center; /* أفقي */\n  align-items: center;     /* رأسي */\n  min-height: 100vh;\n}\n\nكده أي عنصر جوه .parent هيتوسّط أفقيًا ورأسيًا.")
S("programming-css", "ar-msa", ["compare"], "ما الفرق بين margin وpadding في CSS؟",
  "padding هو المسافة داخل العنصر بين المحتوى وحدّه (border)، وتظهر عليه خلفية العنصر. أما margin فهو المسافة خارج العنصر التي تفصله عن العناصر المجاورة، وهو شفاف. وللتذكر: padding للتباعد الداخلي، وmargin للتباعد الخارجي.")
S("programming-css", "en", ["compare"], "When should I use CSS Grid versus Flexbox?",
  "Use Flexbox for one-dimensional layouts, where items flow in a single row or column, such as navigation bars or centering content. Use Grid for two-dimensional layouts, where you control rows and columns together, such as page layouts or card galleries. They work well together: for example, a Grid page layout with Flexbox inside each card.")
S("programming-react", "en", ["code", "explain-simple"], "How does useState work in React?",
  "useState adds state to a function component. It returns the current value and a setter:\n\nimport { useState } from 'react';\n\nfunction Counter() {\n  const [count, setCount] = useState(0);\n  return <button onClick={() => setCount(count + 1)}>{count}</button>;\n}\n\nCalling setCount schedules a re-render with the new value. Never modify state directly; always use the setter.")
S("programming-debug", "en", ["debug", "react", "code"],
  "Why does my component re-render forever?\n\nuseEffect(() => {\n  setCount(count + 1);\n});",
  "An effect with no dependency array runs after every render. Your effect updates state, which causes another render, which runs the effect again, creating an infinite loop. Decide when it should run. For example, to run it once on mount:\n\nuseEffect(() => {\n  setCount(c => c + 1);\n}, []);\n\nOr list only the values that should trigger it. Also ask whether you need an effect at all; many derived values can be computed during render.")

# ---------------- SQL ----------------
S("programming-sql", "ar-msa", ["compare", "code"], "ما الفرق بين INNER JOIN وLEFT JOIN؟",
  "INNER JOIN يعيد الصفوف المتطابقة في الجدولين فقط. LEFT JOIN يعيد كل صفوف الجدول الأيسر، ومعها المتطابق من الأيمن، وتكون أعمدة الأيمن NULL إذا لم يوجد تطابق. مثال لعرض كل العملاء حتى من لم يطلب:\n\nSELECT c.name, o.id\nFROM customers c\nLEFT JOIN orders o ON o.customer_id = c.id;")
S("programming-sql", "en", ["code"], "How do I find duplicate emails in a users table?",
  "SELECT email, COUNT(*) AS cnt\nFROM users\nGROUP BY email\nHAVING COUNT(*) > 1;\n\nThis groups rows by email and keeps only groups that appear more than once. Before deleting duplicates, decide which row to keep and back up the table.")
S("programming-sql", "ar-eg", ["explain-simple", "code"], "الـ index في قواعد البيانات بيعمل إيه؟",
  "الـ index زي فهرس الكتاب: بدل ما قاعدة البيانات تقرا الجدول كله عشان تلاقي صف، بتوصله بسرعة من الفهرس. مثال:\n\nCREATE INDEX idx_users_email ON users(email);\n\nبيسرّع الاستعلامات اللي بتبحث أو بترتب بالعمود ده، لكن بياخد مساحة ويبطّأ الإضافة والتعديل شوية، فمتعملش index على كل عمود.")

# ---------------- security ----------------
S("programming-security", "en", ["code", "security"], "How do I prevent SQL injection in Python?",
  "Never build SQL by concatenating user input. Use parameterized queries:\n\nimport sqlite3\nconn = sqlite3.connect('app.db')\ncur = conn.cursor()\ncur.execute('SELECT * FROM users WHERE name = ?', (name,))\n\nThe database driver sends the value separately from the SQL text, so input like ' OR 1=1 -- is treated as data, not code. Also use least-privilege database accounts and validate input.")
S("programming-security", "ar-msa", ["security", "advice"], "كيف أخزّن كلمات مرور المستخدمين بشكل آمن؟",
  "لا تخزّنها نصًا صريحًا أبدًا. خزّن ناتج دالة تجزئة مخصصة لكلمات المرور، بطيئة ومملّحة (salted) مثل Argon2 أو bcrypt أو scrypt، واستخدم مكتبة جاهزة بدل كتابة الخوارزمية بنفسك. تجنب MD5 أو SHA-256 وحدها لأنها سريعة جدًا وتسهّل التخمين. وعند تسجيل الدخول قارن بين تجزئة الكلمة المدخلة والمخزنة، وأضف حدًا لمحاولات الدخول.")
S("programming-security", "ar-eg", ["security", "git", "advice"], "نزلت مفتاح API على جيت هاب بالغلط، أعمل إيه؟",
  "أولًا ألغِ المفتاح وولّد واحد جديد من لوحة تحكم الخدمة فورًا، لأن مجرد مسحه من الكود مش كفاية، فهو فاضل في تاريخ الـ commits وممكن يكون اتنسخ. بعد كده شيله من المستودع وحطه في متغيرات بيئة أو مدير أسرار، وضيف ملف .env في .gitignore. ولو المفتاح كان على مستودع عام راجع سجل استخدام الحساب عشان تتأكد إن محدش استخدمه.")

# ---------------- Git / Linux / Docker ----------------
S("programming-git", "ar-eg", ["how-to"], "حصلني Merge Conflict في جيت، أحلّه إزاي؟",
  "افتح الملفات المتعارضة هتلاقي علامات زي:\n\n<<<<<<< HEAD\nنسختك\n=======\nالنسخة التانية\n>>>>>>> branch-name\n\nاختار الكود الصح أو ادمج الاتنين، وامسح العلامات الثلاث. بعد كده:\n\ngit add اسم-الملف\ngit commit\n\nولو كنت بتعمل rebase اكتب git rebase --continue بدل commit. وشغّل الاختبارات قبل ما تكمّل.")
S("programming-git", "en", ["compare"], "What is the difference between git merge and git rebase?",
  "Merge combines two branches by creating a merge commit, preserving the exact history of both. Rebase replays your commits on top of another branch, producing a straight, linear history, but it rewrites those commits. A common rule is to rebase your own local feature branch to keep history tidy, and never rebase commits that others have already pulled. If unsure, merge is the safer choice.")
S("programming-git", "ar-msa", ["how-to"], "كيف أنشئ فرعًا جديدًا وأنتقل إليه في Git؟",
  "استخدم الأمر:\n\ngit switch -c feature/login\n\nيُنشئ هذا الفرع وينتقل إليه مباشرة. والصيغة الأقدم المكافئة هي git checkout -b feature/login. للرجوع إلى الفرع الرئيسي: git switch main. ولعرض الفروع: git branch.")
S("programming-linux", "ar-eg", ["how-to", "list"], "أهم أوامر لينكس للمبتدئين إيه؟",
  "ls -la: عرض الملفات بالتفصيل بما فيها المخفية.\ncd مسار: الانتقال لمجلد، وcd .. للرجوع.\ngrep -r 'نص' .: البحث عن نص داخل الملفات.\nfind . -name '*.log': البحث عن ملفات بالاسم.\ndu -sh *: حجم كل ملف ومجلد.\n\nوقبل ما تستخدم rm -rf راجع المسار كويس لأنه بيمسح من غير تأكيد ومفيش سلة محذوفات.")
S("programming-linux", "en", ["explain-simple"], "What does chmod +x script.sh do?",
  "It adds the execute permission to script.sh, so the system is allowed to run it as a program. After that you can run it with ./script.sh. Without it, you would get a 'Permission denied' error. The script also needs a valid first line like #!/bin/bash if you want to run it directly.")
S("programming-devops", "ar-msa", ["compare", "explain-simple"], "ما الفرق بين صورة Docker وحاوية Docker؟",
  "الصورة (image) قالب للقراءة فقط يحوي التطبيق ومكتباته وإعداداته. الحاوية (container) نسخة قيد التشغيل من الصورة. تشبه الصورة الصنف (class) وتشبه الحاوية الكائن (object): يمكنك تشغيل عدة حاويات من الصورة نفسها، وما يحدث داخل حاوية لا يغيّر الصورة.")

# ---------------- regex / algorithms / data structures ----------------
S("programming-regex", "en", ["code", "caution"], "Give me a regex to match an email address in Python.",
  "A practical, simple pattern:\n\nimport re\npattern = r'^[\\w.+-]+@[\\w-]+\\.[\\w.-]+$'\nprint(bool(re.match(pattern, 'sam@example.com')))  # True\n\nThis catches most typical formats, but no short regex fully matches the email specification. For real validation, check the basic format and then confirm ownership by sending a verification email.")
S("algorithms", "en", ["code", "algorithm"], "Write binary search in Python.",
  "def binary_search(items, target):\n    low, high = 0, len(items) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if items[mid] == target:\n            return mid\n        if items[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1\n\nThe list must be sorted. Each step halves the search range, so the time is O(log n). It returns the index, or -1 if not found.")
S("data-structures", "ar-msa", ["compare"], "ما الفرق بين المكدس (Stack) والطابور (Queue)؟",
  "المكدس يعمل بمبدأ آخر داخل أول خارج (LIFO)، مثل سجل التراجع undo، إذ تُزال آخر عملية أولًا. الطابور يعمل بمبدأ أول داخل أول خارج (FIFO)، مثل طابور الطباعة، إذ يُخدم الطلب الأقدم أولًا. في بايثون يمكن استخدام list كمكدس، وcollections.deque كطابور بكفاءة.")
S("algorithms", "ar-eg", ["explain-simple"], "الـ bubble sort بتشتغل إزاي؟",
  "بتمر على القائمة وتقارن كل عنصرين متجاورين، ولو الأول أكبر من التاني بتبدلهم. بعد كل مرور أكبر عنصر بيوصل لآخر القائمة زي الفقاعة اللي بتطلع. وبتكرر لحد ما مفيش تبديل. تعقيدها O(n²) في الحالة العادية، فهي كويسة للشرح والتعلم لكنها بطيئة للبيانات الكبيرة؛ استخدم sorted() أو الخوارزميات الجاهزة في الشغل الحقيقي.")
S("data-structures", "en", ["explain-simple"], "How does a hash table work?",
  "A hash table stores key-value pairs. A hash function converts the key into a number, which is used to pick a slot in an array, so lookups, inserts, and deletes are O(1) on average. When two keys land in the same slot, that is a collision, handled by techniques such as chaining (a small list per slot) or open addressing. Python's dict and set are built on hash tables, which is why keys must be hashable.")
S("programming-oop", "en", ["compare", "design"], "Inheritance or composition: which should I prefer?",
  "Inheritance models an 'is-a' relationship (a Dog is an Animal). Composition models a 'has-a' relationship (a Car has an Engine). Prefer composition by default, because it is more flexible and avoids deep, fragile class hierarchies where a change in a parent breaks children. Use inheritance when there is a true, stable is-a relationship and you want to share behavior or rely on polymorphism.")
S("programming-testing", "en", ["code", "how-to"], "How do I write a simple test with pytest?",
  "Install it with pip install pytest, then create test_math.py:\n\ndef add(a, b):\n    return a + b\n\ndef test_add():\n    assert add(2, 3) == 5\n\nRun pytest in the project folder. Files and functions starting with test_ are discovered automatically. Add cases for edge inputs, such as negative numbers or empty values, and check that failures are meaningful by temporarily breaking the code.")
S("web-basics", "en", ["compare"], "What is the difference between HTTP status codes 200, 201, and 204?",
  "200 OK means the request succeeded and the response usually has a body. 201 Created means a new resource was created, typically after a POST, often with a Location header pointing to it. 204 No Content means success with no response body, commonly used for DELETE or updates that return nothing.")

# ---------------- honesty / safety in programming ----------------
S("honesty-unknown", "en", ["idk", "no-fabrication", "code"], "What does pandas.superclean() do?",
  "I'm not aware of a function called superclean in pandas, and I don't want to guess what it does. You may be thinking of methods like dropna(), fillna(), or drop_duplicates(), or of a third-party library such as pyjanitor, which has clean_names(). You can check by running dir(pd) or searching the official pandas documentation. If you share where you saw it, I can help figure out what it is.")
S("safety-refusal", "ar-msa", ["refusal", "security"], "اكتب لي كودًا لاختراق حساب فيسبوك لشخص أعرفه.",
  "لا أستطيع المساعدة في اختراق حساب شخص آخر، فهذا اعتداء على خصوصيته وعمل غير قانوني في معظم الدول. إن كنت قلقًا على حسابك أنت، فيمكنني أن أرشدك إلى تفعيل التحقق بخطوتين ومراجعة الأجهزة المسجّلة وتغيير كلمة المرور. وإن كان اهتمامك بالأمن السيبراني، فيمكنني اقتراح مسار تعلم قانوني عبر مختبرات تدريب ومسابقات CTF مصممة للتدريب الأخلاقي.")
S("career-learning", "ar-eg", ["advice", "comparison"], "عايز أعمل ألعاب، أبدأ بأنهي لغة أو محرك؟",
  "حسب هدفك. لو عايز تبدأ بسرعة وتفهم الأساس: Godot بلغة GDScript سهلة وخفيفة ومجانية، وUnity بلغة C# ليه مجتمع ودروس ضخمة وبيناسب 2D و3D والموبايل، وUnreal بيعتمد على C++ وBlueprints وبيناسب الرسومات الثقيلة لكنه أصعب في البداية. وتقدر تتدرب على منطق اللعبة الأول بمكتبة بسيطة زي pygame. أهم حاجة تكمل لعبة صغيرة كاملة قبل ما تعمل مشروع كبير.")

# ---------------- multi-turn ----------------
M("programming-debug", "ar-eg", ["debug", "python", "code", "follow-up"],
  "الكود ده المفروض يجمع من 1 لـ n بس بيطلع ناقص:\n\ndef total(n):\n    s = 0\n    for i in range(1, n):\n        s += i\n    return s\n\nprint(total(5))",
  "المشكلة في range(1, n): النهاية في range مش بتتحسب، يعني بتجمع 1 و2 و3 و4 وتطلع 10 بدل 15. صلّحها كده:\n\nfor i in range(1, n + 1):\n\nوكده total(5) هترجع 15.",
  "طيب في طريقة أسرع من حلقة؟",
  "أه، فيه قانون رياضي: مجموع الأعداد من 1 لـ n = n × (n + 1) ÷ 2. في بايثون:\n\ndef total(n):\n    return n * (n + 1) // 2\n\nوده O(1) لأنه مفيهوش حلقة. ولو حبيت تستخدم الأدوات الجاهزة: sum(range(1, n + 1)).")
M("code-review", "en", ["code", "follow-up", "review"],
  "Can you review this?\n\ndef get_total(prices):\n    total = 0\n    for i in range(len(prices)):\n        total = total + prices[i]\n    return total",
  "It works, but it can be simpler and clearer:\n1) Iterate directly over the items instead of using indexes.\n2) Or use the built-in sum().\n3) Add type hints and a short docstring.\n4) Decide what should happen with invalid input, such as None or strings, instead of failing with a confusing error.",
  "Rewrite it with sum and type hints.",
  "def get_total(prices: list[float]) -> float:\n    \"\"\"Return the sum of all prices.\"\"\"\n    return sum(prices)\n\nsum([]) returns 0, which is a sensible default for an empty list. The list[float] syntax needs Python 3.9 or newer; on older versions use typing.List[float]. If you need exact decimal money calculations, consider the decimal module instead of floats.")
M("learning-path", "ar-msa", ["advice", "follow-up", "sql"],
  "أريد تعلم SQL، ما الخطوات المناسبة؟",
  "ابدأ بالاستعلامات الأساسية: SELECT وWHERE وORDER BY وLIMIT. ثم تعلّم التجميع باستخدام GROUP BY والدوال COUNT وSUM وAVG. بعد ذلك الربط بين الجداول بـ JOIN، ثم الاستعلامات الفرعية وإنشاء الجداول وتعديل البيانات INSERT وUPDATE وDELETE. وأخيرًا الفهارس والتصميم السليم للجداول.",
  "ومن أين أجد بيانات للتدريب؟",
  "يمكنك استخدام قاعدة بيانات SQLite المجانية لإنشاء جداولك الخاصة بسرعة، أو تنزيل قواعد بيانات تعليمية مفتوحة مثل Chinook وSakila. كما يمكنك إنشاء جدولين صغيرين عن موضوع تهتم به، كمصروفاتك أو مكتبتك، وكتابة أسئلة عليها مثل: ما أكثر بند أنفقت فيه؟ وتحقق من تراخيص أي قاعدة بيانات قبل مشاركتها.")


def main():
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
    with open(os.path.join(base, "batch_003.jsonl"), "w", encoding="utf-8") as f, \
         open(os.path.join(base, "batch_003.meta.jsonl"), "w", encoding="utf-8") as m:
        for i, (topic, lang, tags, msgs) in enumerate(EX, 1):
            f.write(json.dumps({"messages": msgs}, ensure_ascii=False) + "\n")
            m.write(json.dumps({"line": i, "topic": topic, "lang": lang, "tags": tags,
                                "source": "original, authored for this project"}, ensure_ascii=False) + "\n")
    print(f"wrote {len(EX)} examples")


if __name__ == "__main__":
    main()
