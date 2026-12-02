#!/usr/bin/env python3
"""Batch 004: heavily programming-focused, original hand-authored examples.
Writes data/batch_004.jsonl (+ .meta.jsonl)."""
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


# ======================= Python =======================
S("programming-python", "en", ["code"], "How do enumerate and zip work in Python?",
  """enumerate gives you an index along with each item:

names = ['Ana', 'Omar', 'Lina']
for i, name in enumerate(names, start=1):
    print(i, name)

zip walks several iterables in parallel:

scores = [90, 85, 77]
for name, score in zip(names, scores):
    print(name, score)

zip stops at the shortest iterable. Use itertools.zip_longest if you need to keep going until the longest one ends.""")
S("programming-python", "en", ["code", "advanced"], "How do I write my own context manager in Python?",
  """Implement __enter__ and __exit__:

import time

class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        print(f'Took {time.perf_counter() - self.start:.3f}s')
        return False  # do not swallow exceptions

with Timer():
    sum(range(1_000_000))

__exit__ runs even if the block raises an exception. For simple cases, the @contextlib.contextmanager decorator on a generator function is shorter.""")
S("programming-python", "en", ["code"], "What is a dataclass in Python?",
  """A dataclass automatically generates boilerplate such as __init__, __repr__, and __eq__ for classes that mainly hold data:

from dataclasses import dataclass, field

@dataclass
class Player:
    name: str
    score: int = 0
    items: list = field(default_factory=list)

p = Player('Sam')
print(p)  # Player(name='Sam', score=0, items=[])

Use field(default_factory=list) for mutable defaults, and @dataclass(frozen=True) if the objects should be immutable.""")
S("programming-python", "ar-msa", ["code", "explain-simple"], "اشرح التقطيع (slicing) في القوائم بأمثلة.",
  """الصيغة العامة: قائمة[بداية:نهاية:خطوة]، والنهاية غير مشمولة.

items = [10, 20, 30, 40, 50]
items[1:4]   # [20, 30, 40]
items[:2]    # [10, 20]
items[-3:]   # [30, 40, 50] آخر ثلاثة عناصر
items[::2]   # [10, 30, 50] كل عنصر ثانٍ
items[::-1]  # [50, 40, 30, 20, 10] عكس القائمة

التقطيع ينشئ قائمة جديدة ولا يغيّر الأصلية.""")
S("programming-python", "en", ["code", "common-mistake"], "What is the difference between a shallow copy and a deep copy in Python?",
  """A shallow copy creates a new outer container but reuses the inner objects. A deep copy duplicates everything recursively.

import copy

a = [[1, 2], [3]]
b = a.copy()             # shallow
b[0].append(9)
print(a)                 # [[1, 2, 9], [3]]  (a changed too!)

c = copy.deepcopy(a)
c[0].append(7)
print(a)                 # unchanged by c

If your data has nested lists or dictionaries and you plan to modify them independently, use copy.deepcopy.""")
S("programming-python", "ar-eg", ["code", "how-to"], "إزاي أكتب في ملف نصي وأضيف عليه من غير ما أمسح اللي فيه؟",
  """استخدم وضع الإضافة 'a':

with open('log.txt', 'a', encoding='utf-8') as f:
    f.write('سطر جديد\\n')

الوضع 'w' بيمسح الملف ويكتب من الأول، والوضع 'a' بيضيف في آخره. ولو عايز تقرا وتكتب مع بعض استخدم 'r+'. وخلي بالك من \\n لأن write مش بتضيف سطر جديد لوحدها.""")
S("programming-python", "en", ["code", "http"], "How do I call a JSON API from Python with the requests library?",
  """import requests

try:
    resp = requests.get('https://api.example.com/items', params={'limit': 5}, timeout=10)
    resp.raise_for_status()
    data = resp.json()
except requests.RequestException as e:
    print('Request failed:', e)

Always set a timeout, because requests waits forever by default. raise_for_status() turns HTTP errors like 404 or 500 into exceptions, and params builds the query string safely. Install it with pip install requests.""")
S("programming-python", "en", ["code", "compare"], "Should I use pathlib or os.path in Python?",
  """Prefer pathlib in new code. It is object-oriented and more readable:

from pathlib import Path

p = Path('data') / 'notes.txt'
if p.exists():
    text = p.read_text(encoding='utf-8')
print(p.suffix, p.stem, p.parent)

The / operator joins paths correctly on every operating system. os.path still works and appears in older code, but pathlib covers most tasks with less code.""")
S("programming-python", "ar-msa", ["explain-simple", "code"], "ما هي دالة lambda ومتى لا يُنصح باستخدامها؟",
  """lambda دالة مجهولة تحتوي تعبيرًا واحدًا، وتناسب الاستخدام السريع، مثل مفتاح الترتيب:

people = [('Ali', 30), ('Sara', 25)]
people.sort(key=lambda p: p[1])

لا يُنصح بها عندما تحتاج منطقًا من عدة أسطر أو اسمًا واضحًا أو توثيقًا أو اختبارًا، أو عندما تُسنَد إلى متغير. في هذه الحالات استخدم def، فهي أوضح وأسهل في تتبع الأخطاء.""")
S("programming-python", "en", ["explain-simple", "advanced"], "What is the GIL in Python, and when should I use threads or processes?",
  "In standard CPython, the Global Interpreter Lock lets only one thread execute Python bytecode at a time. So threads do not speed up CPU-heavy pure-Python code, but they work well for I/O-bound tasks such as network calls or file reads, because a thread releases the lock while waiting. For CPU-bound work, use the multiprocessing module (separate processes) or libraries that do the heavy work in native code, like NumPy. Recent Python versions also offer an optional free-threaded build, but it is not the default, so check your version's documentation before relying on it.")
S("programming-python", "en", ["code", "async"], "Show a simple asyncio example that runs tasks concurrently.",
  """import asyncio

async def fetch(n):
    await asyncio.sleep(1)  # simulates I/O
    return n * 10

async def main():
    results = await asyncio.gather(fetch(1), fetch(2), fetch(3))
    print(results)  # [10, 20, 30]

asyncio.run(main())

The three tasks wait at the same time, so the whole program takes about 1 second instead of 3. asyncio helps with I/O-bound work, not CPU-bound calculations.""")
S("programming-python", "ar-eg", ["code"], "إيه أهم دوال التعامل مع النصوص في بايثون؟",
  """'a,b,c'.split(',')        # ['a', 'b', 'c'] بتقسم النص لقائمة
' - '.join(['x', 'y'])    # 'x - y' بتدمج قائمة في نص
'  hi  '.strip()          # 'hi' بتشيل المسافات من الأطراف
'Hello'.lower()           # 'hello'
'cat'.replace('c', 'b')   # 'bat'
'python'.startswith('py') # True

النصوص في بايثون immutable، يعني كل دالة بترجع نص جديد ومش بتعدّل الأصلي.""")
S("programming-python", "en", ["code"], "How do I count how often each item appears in Python?",
  """Use collections.Counter:

from collections import Counter

c = Counter('banana')
print(c)                  # Counter({'a': 3, 'n': 2, 'b': 1})
print(c.most_common(1))   # [('a', 3)]

It works with any iterable, for example Counter(words) after splitting a text into words.""")
S("programming-python", "en", ["code", "how-to"], "How do I build a small command-line tool with argparse?",
  """import argparse

parser = argparse.ArgumentParser(description='Greet someone')
parser.add_argument('name')
parser.add_argument('--times', type=int, default=1)
args = parser.parse_args()

for _ in range(args.times):
    print(f'Hello, {args.name}!')

Run it with: python greet.py Sam --times 2

argparse generates -h/--help automatically, validates types, and prints clear errors for missing arguments.""")
S("programming-python", "en", ["code", "best-practice"], "Why use logging instead of print in Python?",
  """logging gives levels, timestamps, and configurable output without changing your code:

import logging

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s %(levelname)s %(message)s')
logging.info('Started')
logging.warning('Disk almost full')
logging.error('Failed to save file')

You can send logs to a file, silence debug messages in production by raising the level, and filter by module. print is fine for quick experiments, but logging is better for real applications.""")

# ---- Python debugging ----
S("programming-debug", "en", ["debug", "python", "code"],
  "Why do I get UnboundLocalError?\n\ncount = 0\ndef inc():\n    count += 1\ninc()",
  """Because count += 1 assigns to count inside the function, Python treats count as a local variable for the whole function. When it tries to read the local count before it has a value, it raises UnboundLocalError.

Better fixes: pass the value in and return the result:

def inc(count):
    return count + 1
count = inc(count)

Or, if you really need module-level state, declare global count inside the function, though that makes code harder to test.""")
S("programming-debug", "ar-eg", ["debug", "python", "environment"],
  "عملت pip install requests ولسه بيقولي ModuleNotFoundError: No module named 'requests'",
  """غالبًا pip بيسطّب على نسخة بايثون غير اللي بتشغّل بيها الكود. جرّب:

python -m pip install requests

كده بيتأكد إن التسطيب على نفس المفسّر اللي بتشغّل بيه. وتقدر تشوف أنهي مفسّر شغال بـ:

python -c "import sys; print(sys.executable)"

وتأكد إن البيئة الافتراضية متفعلة، ولو بتستخدم محرر زي VS Code اختار المفسّر الصح من إعداداته.""")
S("programming-debug", "ar-msa", ["debug", "python"], "ما سبب IndentationError في بايثون وكيف أتجنبه؟",
  "بايثون تعتمد على المسافات البادئة لتحديد الكتل البرمجية، فيظهر الخطأ عندما تكون غير متسقة أو غائبة. من أسبابه: خلط التبويب (Tab) مع المسافات، أو عدم إزاحة السطر بعد نقطتين `:`، أو إزاحة سطر زائدة. الحل: استخدم 4 مسافات في كل مستوى، واضبط المحرر لتحويل Tab إلى مسافات، ومرر المحرر لإظهار الأحرف الخفية إن لزم، وتأكد أن الأسطر داخل الكتلة الواحدة لها الإزاحة نفسها.")
S("programming-debug", "en", ["debug", "python", "code", "common-mistake"],
  "Why does this crash?\n\nnums = [3, 1, 2]\nsorted_nums = nums.sort()\nprint(sorted_nums[0])",
  """list.sort() sorts the list in place and returns None, so sorted_nums is None, and None[0] raises a TypeError. Use one of these:

nums.sort()                 # modifies nums
print(nums[0])

sorted_nums = sorted(nums)  # returns a new sorted list
print(sorted_nums[0])

A good rule: methods that modify a built-in container in place usually return None.""")
S("programming-debug", "en", ["debug", "python", "code", "common-mistake"],
  "Why does this print [2, 2, 2]?\n\nfuncs = [lambda: i for i in range(3)]\nprint([f() for f in funcs])",
  """Closures capture the variable i, not its value at that moment. After the loop finishes, i is 2, so every lambda returns 2. Bind the current value with a default argument:

funcs = [lambda i=i: i for i in range(3)]
print([f() for f in funcs])  # [0, 1, 2]

The same late-binding behavior appears in regular nested functions defined in a loop.""")

# ======================= JavaScript / TypeScript / Node =======================
S("programming-javascript", "en", ["code", "async", "performance"], "What is the difference between running awaits one by one and using Promise.all?",
  """Awaiting one after another runs the tasks sequentially:

const a = await fetchA();
const b = await fetchB();   // starts only after A finishes

Promise.all starts them together:

const [a, b] = await Promise.all([fetchA(), fetchB()]);

If each takes 1 second, the first version takes about 2 seconds and the second about 1. Promise.all rejects as soon as any promise rejects; use Promise.allSettled when you want every result, successful or not.""")
S("programming-javascript", "en", ["code", "dom"], "What is event delegation in JavaScript?",
  """Instead of adding a listener to every child, add one listener to a parent and check which child was clicked:

const list = document.querySelector('#todo-list');
list.addEventListener('click', (e) => {
  const item = e.target.closest('li');
  if (!item) return;
  item.classList.toggle('done');
});

It uses fewer listeners and also works for items added later, because the click bubbles up to the parent.""")
S("programming-debug", "ar-eg", ["debug", "javascript", "code", "common-mistake"],
  "ليه بيطبع 3 تلات مرات؟\n\nfor (var i = 0; i < 3; i++) {\n  setTimeout(() => console.log(i), 0);\n}",
  """لأن var نطاقها على مستوى الدالة، فكل الـ callbacks بتشارك نفس المتغير i، ولما بتتنفذ بعد انتهاء الحلقة قيمته بتكون 3. الحل إنك تستخدم let، لأنه بيعمل نسخة جديدة من المتغير في كل دورة:

for (let i = 0; i < 3; i++) {
  setTimeout(() => console.log(i), 0);
}

كده هيطبع 0 و1 و2.""")
S("programming-javascript", "ar-msa", ["code"], "اشرح التفكيك (destructuring) والعامل spread في جافاسكريبت.",
  """التفكيك يستخرج القيم من الكائنات والمصفوفات:

const { name, age } = user;
const [first, ...rest] = [1, 2, 3];   // first = 1, rest = [2, 3]

والعامل ... ينشر عناصر المصفوفة أو خصائص الكائن:

const merged = { ...defaults, ...options };
const copy = [...items];

ملاحظة: النسخ بهذه الطريقة سطحي (shallow)، فالكائنات المتداخلة تبقى مشتركة بين النسخة والأصل.""")
S("programming-javascript", "en", ["code", "browser"], "How do I store an object in localStorage?",
  """localStorage stores only strings, so serialize with JSON:

localStorage.setItem('settings', JSON.stringify({ theme: 'dark' }));
const settings = JSON.parse(localStorage.getItem('settings') ?? '{}');

Limits: roughly 5 MB per origin, synchronous access, and any script on the page can read it. Do not store passwords, tokens, or other sensitive data there.""")
S("programming-debug", "en", ["debug", "javascript", "common-mistake"], "Why does Number('abc') give NaN, and how do I check for it?",
  "Number('abc') cannot be converted to a valid number, so it returns NaN (Not a Number). NaN is special because NaN === NaN is false, so you cannot compare it with ===. Use Number.isNaN(value) instead. Also note that parseInt('12px') returns 12 because it reads the numeric prefix, while Number('12px') returns NaN. Choose the function that matches your intent, and validate user input before calculating with it.")
S("programming-typescript", "en", ["compare"], "What is the difference between interface and type in TypeScript?",
  "Both can describe the shape of an object, and in many cases they are interchangeable. Interfaces can be extended with extends and can be merged by declaring the same interface twice, which is useful for augmenting libraries. Type aliases are more flexible: they can name unions (type Id = string | number), tuples, and mapped types. A common guideline is to use interface for object shapes that others may extend, and type for unions and more complex type expressions. Follow your project's existing convention.")
S("programming-typescript", "en", ["code", "explain-simple"], "What is the difference between any and unknown in TypeScript?",
  """any turns off type checking for a value, so mistakes slip through. unknown means 'a value of some type I have not checked yet', and TypeScript forces you to narrow it before use:

function print(x: unknown) {
  if (typeof x === 'string') {
    console.log(x.toUpperCase());  // safe here
  }
}

Prefer unknown for data from outside your program, such as parsed JSON, and avoid any except as a last resort.""")
S("programming-node", "en", ["code", "how-to"], "How do I make a minimal Express server?",
  """npm install express

Then create server.js:

const express = require('express');
const app = express();

app.use(express.json());
app.get('/hello', (req, res) => {
  res.json({ message: 'hi' });
});

app.listen(3000, () => console.log('Listening on http://localhost:3000'));

Run node server.js and open /hello. Add error-handling middleware and input validation before using it in production.""")
S("programming-node", "en", ["compare"], "What is the difference between npm install and npm ci?",
  "npm install reads package.json, may update package-lock.json, and installs whatever satisfies the version ranges. npm ci installs exactly the versions in package-lock.json, deletes any existing node_modules first, and fails if the lock file and package.json disagree. Use npm install during development when adding or updating packages, and npm ci in CI/CD pipelines and deployments for reproducible, faster, cleaner installs.")

# ======================= Web: HTML / CSS / React =======================
S("programming-html", "ar-msa", ["best-practice", "accessibility"], "ما أهمية عناصر HTML الدلالية؟",
  "العناصر الدلالية مثل header وnav وmain وarticle وsection وfooter وbutton تصف معنى المحتوى لا شكله فقط. فائدتها: تحسّن إمكانية الوصول لأن قارئات الشاشة تعتمد عليها في التنقل، وتفيد محركات البحث، وتجعل الشيفرة أوضح. استخدم button للأزرار بدل div لأنه يدعم لوحة المفاتيح تلقائيًا، وأضف نصًا بديلًا alt للصور، واربط label بحقول النماذج.")
S("programming-css", "ar-eg", ["code", "responsive"], "إزاي أخلّي الصفحة تتظبط على الموبايل؟",
  """أول حاجة حط الـ viewport في الـ head:

<meta name="viewport" content="width=device-width, initial-scale=1">

وبعد كده استخدم media queries:

.cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }

@media (max-width: 600px) {
  .cards { grid-template-columns: 1fr; }
}

كده الكروت 3 في الصف على الشاشة الكبيرة وعمود واحد على الموبايل. واستخدم وحدات نسبية زي % وrem وmax-width: 100% للصور.""")
S("programming-css", "en", ["explain-simple"], "How does CSS specificity work?",
  "When rules conflict, the more specific selector wins. Roughly from strongest to weakest: inline styles, then ID selectors (#nav), then classes, attributes, and pseudo-classes (.link, [type=text], :hover), then element selectors (a, div). If specificity is equal, the rule that appears later wins. For example, #nav a (one ID plus one element) beats .link (one class). Using !important overrides the normal order, but overusing it makes CSS hard to maintain, so prefer fixing selectors or structure.")
S("programming-react", "ar-eg", ["compare", "explain-simple"], "إيه الفرق بين props وstate في React؟",
  "الـ props بيتبعتوا من الكومبوننت الأب للابن للقراءة بس، والابن مينفعش يعدلهم. أما الـ state فهو بيانات جوه الكومبوننت نفسه وبتتغير مع الوقت، وكل ما تتغير بيحصل إعادة رسم. يعني props زي المعاملات اللي بتتمرر لدالة، وstate زي المتغيرات اللي بتتحفظ بين الاستدعاءات. ولو الابن محتاج يغيّر بيانات الأب، الأب بيبعتله دالة كـ prop وهو يستدعيها.")
S("programming-react", "en", ["explain-simple", "common-mistake"], "Why does React need a key prop in lists?",
  "Keys let React identify which items changed, were added, or were removed between renders, so it can update the DOM efficiently and preserve each item's state. Use a stable, unique identifier such as a database id: items.map(item => <Row key={item.id} ... />). Avoid using the array index as a key when the list can be reordered, filtered, or have items inserted, because React may attach the wrong state, such as input text, to the wrong item.")

# ======================= SQL =======================
S("programming-sql", "en", ["code", "explain-simple"], "What is a CTE in SQL and when should I use one?",
  """A CTE (common table expression) is a named temporary result defined with WITH, which makes complex queries easier to read:

WITH recent_orders AS (
  SELECT customer_id, amount
  FROM orders
  WHERE created_at >= '2026-01-01'
)
SELECT customer_id, COUNT(*) AS orders, SUM(amount) AS total
FROM recent_orders
GROUP BY customer_id;

Use CTEs to break a query into steps or reuse a subquery within the same statement. Performance is often similar to a subquery, but it depends on the database.""")
S("programming-sql", "ar-msa", ["code", "explain-simple"], "ما المقصود بالمعاملات (Transactions) وخصائص ACID؟",
  """المعاملة مجموعة عمليات تُنفَّذ كوحدة واحدة: إما تنجح كلها أو تُلغى كلها. مثال تحويل مبلغ:

BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE id = 1;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;
COMMIT;  -- أو ROLLBACK عند حدوث خطأ

خصائص ACID:
الذرّية (Atomicity): الكل أو لا شيء.
الاتساق (Consistency): تبقى البيانات ضمن القواعد المعرّفة.
العزل (Isolation): المعاملات المتزامنة لا تفسد بعضها.
الديمومة (Durability): ما تم تثبيته لا يضيع بعد الانقطاع.""")
S("programming-sql", "en", ["code", "advanced"], "How do I get the highest-paid employee per department in SQL?",
  """Use a window function:

SELECT dept, name, salary
FROM (
  SELECT dept, name, salary,
         ROW_NUMBER() OVER (PARTITION BY dept ORDER BY salary DESC) AS rn
  FROM employees
) ranked
WHERE rn = 1;

PARTITION BY restarts the numbering for each department, and ORDER BY salary DESC puts the highest salary first. Use RANK() instead if you want ties to all be included.""")
S("programming-sql", "ar-eg", ["code", "common-mistake"], "ليه WHERE col = NULL مبترجعش حاجة؟",
  """لأن NULL معناها قيمة مجهولة، وأي مقارنة بـ = مع قيمة مجهولة نتيجتها unknown مش true. استخدم:

SELECT * FROM users WHERE phone IS NULL;
SELECT * FROM users WHERE phone IS NOT NULL;

ولو عايز تحط قيمة بديلة في النتيجة استخدم COALESCE:

SELECT COALESCE(phone, 'غير متوفر') FROM users;""")

# ======================= Other languages =======================
S("programming-java", "en", ["code", "common-mistake"], "What is the difference between == and equals() in Java?",
  """For objects, == compares references (whether both variables point to the same object), while equals() compares content when the class overrides it. For strings:

String a = new String("hi");
String b = new String("hi");
System.out.println(a == b);       // false
System.out.println(a.equals(b));  // true

Use equals() to compare string contents, and == for primitives like int. Call it on a non-null value, for example "hi".equals(input), to avoid a NullPointerException.""")
S("programming-java", "en", ["compare"], "When should I use ArrayList or LinkedList in Java?",
  "ArrayList is backed by an array: get(index) is O(1), adding at the end is amortized O(1), and inserting or removing in the middle is O(n) because items shift. LinkedList inserts or removes in O(1) once you hold the node, but finding an index takes O(n), and it uses more memory per element. In practice ArrayList is the better default for most cases, including because of better cache behavior. Consider ArrayDeque for queue or stack use.")
S("programming-c", "ar-msa", ["code", "explain-simple"], "ما هو المؤشر (Pointer) في لغة C؟",
  """المؤشر متغير يخزّن عنوان موقع في الذاكرة بدل تخزين القيمة نفسها:

int x = 5;
int *p = &x;   // p يحمل عنوان x
*p = 10;       // التعديل عبر المؤشر
printf("%d", x);  // يطبع 10

الرمز & يعطي العنوان، والرمز * يصل إلى القيمة المخزّنة في العنوان. تحذير: لا تستخدم مؤشرًا غير مهيّأ أو يشير إلى ذاكرة تم تحريرها، فهذا يسبب سلوكًا غير متوقع وأخطاء أمنية.""")
S("programming-cpp", "en", ["code", "best-practice"], "Why should I use std::unique_ptr in C++?",
  """unique_ptr owns a dynamically allocated object and deletes it automatically when it goes out of scope, preventing memory leaks:

#include <memory>

struct Player { int hp = 100; };

auto p = std::make_unique<Player>();
p->hp -= 10;

It cannot be copied, only moved (std::move), which expresses single ownership. Prefer smart pointers and make_unique over raw new and delete in modern C++.""")
S("programming-csharp", "en", ["code"], "How do I filter and transform a list with LINQ in C#?",
  """using System.Linq;

var numbers = new List<int> { 1, 2, 3, 4, 5, 6 };
var evens = numbers.Where(n => n % 2 == 0).ToList();   // 2, 4, 6
var squares = numbers.Select(n => n * n).ToList();     // 1, 4, 9, ...

Where filters and Select transforms. LINQ queries are lazy: they run when you enumerate the result, for example with ToList() or a foreach loop.""")
S("programming-go", "en", ["code", "concurrency"], "How do goroutines and WaitGroup work in Go?",
  """A goroutine is a lightweight function running concurrently, started with go. A WaitGroup waits for a group of goroutines to finish:

var wg sync.WaitGroup
for i := 1; i <= 3; i++ {
    wg.Add(1)
    go func(n int) {
        defer wg.Done()
        fmt.Println(n)
    }(i)
}
wg.Wait()

The output order is not guaranteed. Without wg.Wait(), main could exit before the goroutines finish.""")
S("programming-rust", "en", ["explain-simple", "code"], "What is ownership in Rust?",
  """Rust manages memory without a garbage collector using ownership rules: each value has one owner, and when the owner goes out of scope the value is dropped. Assigning moves ownership:

let s1 = String::from("hi");
let s2 = s1;          // s1 is moved; using s1 now is a compile error
let s3 = s2.clone();  // explicit deep copy

You can also borrow with references: &s2 for read-only access, or &mut s2 for exclusive mutable access. The compiler checks these rules at compile time, preventing many memory bugs.""")
S("programming-kotlin", "ar-eg", ["compare", "mobile"], "إيه الفرق بين val وvar في كوتلن؟",
  "val معناها قيمة للقراءة فقط بعد ما تتحط (مينفعش تعيد إسنادها)، وvar معناها متغير تقدر تغيّره. الأفضل تستخدم val كأساس وvar بس لما تحتاج. كوتلن بتستنتج النوع لوحدها: val name = 'Ali' نوعه String. وده بيخلي كود أندرويد أأمن وأوضح.")
S("programming-bash", "en", ["code", "how-to"], "How do I rename all .txt files to .md in a folder with Bash?",
  """for f in *.txt; do
  mv "$f" "${f%.txt}.md"
done

${f%.txt} removes the .txt suffix from the name, and the quotes keep filenames with spaces safe. Test first by replacing mv with echo mv to see what would happen, because renames cannot be undone easily.""")

# ======================= Algorithms / data structures / design =======================
S("algorithms", "en", ["analysis"], "What are the time complexities of common Python list, dict, and set operations?",
  "Typical average cases: list indexing O(1); list append O(1) amortized; checking `x in list` O(n); inserting or deleting at the start of a list O(n); dict and set lookup, insert, and delete O(1) on average; iterating over any of them O(n); sorting O(n log n). The practical lesson: if you check membership many times, convert the list to a set or use a dict first.")
S("algorithms", "ar-eg", ["code", "performance"], "إزاي أسرّع حساب فيبوناتشي؟",
  """الحل العادي بيعيد حساب نفس القيم كتير فبيبقى بطيء جدًا (نمو أسي):

def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

الأسرع تستخدم memoization يحفظ النتايج:

from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

كده الحساب O(n). ولو n كبير جدًا استخدم حلقة عادية عشان تتجنب حد عمق الاستدعاء في بايثون.""")
S("algorithms", "en", ["code", "algorithm"], "Solve Two Sum in Python.",
  """Given a list of numbers and a target, return the indexes of two numbers that add up to it.

def two_sum(nums, target):
    seen = {}  # value -> index
    for i, n in enumerate(nums):
        need = target - n
        if need in seen:
            return [seen[need], i]
        seen[n] = i
    return None

print(two_sum([2, 7, 11, 15], 9))  # [0, 1]

One pass with a dictionary gives O(n) time and O(n) space, instead of O(n²) for checking every pair.""")
S("algorithms", "ar-msa", ["code"], "اكتب دالة للتحقق من أن النص متناظر (Palindrome).",
  """def is_palindrome(text):
    cleaned = ''.join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]

print(is_palindrome('A man, a plan, a canal: Panama'))  # True
print(is_palindrome('مرحبا'))                          # False

تُهمل الدالة المسافات وعلامات الترقيم وتتجاهل حالة الأحرف، ثم تقارن النص المنظف بعكسه.""")
S("data-structures", "en", ["code", "explain-simple"], "How does a singly linked list work?",
  """A linked list is a chain of nodes; each node stores a value and a reference to the next node:

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)

Inserting at the head is O(1), but finding an item or reaching the nth element is O(n) because you must walk the chain. Unlike arrays, there is no direct indexing, but inserting or deleting at a known node does not require shifting elements.""")
S("software-design", "en", ["best-practice", "design"], "What does the Single Responsibility Principle mean?",
  "It means a class or module should have only one reason to change, i.e. one clear responsibility. For example, a Report class that both calculates totals and saves files to disk has two reasons to change: the calculation rules and the storage format. Splitting it into a calculator and a writer makes each part easier to test, reuse, and modify. It is a guideline, not a rule to follow blindly; avoid splitting so much that the code becomes harder to follow.")
S("software-design", "en", ["compare"], "REST or GraphQL: how do they differ?",
  "REST exposes multiple endpoints, one per resource (for example /users/5), and the server decides the shape of each response. GraphQL exposes a single endpoint where the client describes exactly which fields it needs, which can reduce over-fetching and the number of round trips. REST is simpler, cache-friendly with HTTP, and widely understood. GraphQL adds flexibility but also complexity in schemas, caching, and query cost control. Choose based on your clients' needs and your team's experience.")

# ======================= Networking / security / DevOps =======================
S("networking", "ar-msa", ["explain-simple"], "ماذا يحدث عندما أكتب عنوان موقع في المتصفح؟",
  "1) يبحث المتصفح عن عنوان IP للموقع عبر نظام DNS.\n2) يفتح اتصال TCP مع الخادم، ومع HTTPS تتم مصافحة TLS لتشفير الاتصال.\n3) يرسل طلب HTTP، مثل GET للصفحة.\n4) يعيد الخادم استجابة تحوي HTML، وقد تُخدَم من ذاكرة مؤقتة أو شبكة توصيل محتوى.\n5) يحلل المتصفح HTML ويطلب CSS وJavaScript والصور، ثم يرسم الصفحة. وتختلف التفاصيل حسب الموقع والإعدادات.")
S("programming-security", "ar-eg", ["security", "web"], "يعني إيه XSS وأمنع نفسي منه إزاي؟",
  """XSS هو إن مهاجم يحقن كود جافاسكريبت في صفحتك عن طريق مدخلات مستخدم مش متنضفة، فيتنفذ في متصفح المستخدمين التانيين ويسرق جلسات أو بيانات. الوقاية:

1) اعمل escape للمخرجات حسب السياق (HTML، خاصية، رابط).
2) استخدم textContent بدل innerHTML لما تعرض نص.
3) استخدم إطار شغل بيعمل escape تلقائي زي React، وتجنب dangerouslySetInnerHTML.
4) لو لازم تسمح بـHTML نضّفه بمكتبة معروفة.
5) فعّل Content-Security-Policy كطبقة حماية إضافية.""")
S("programming-security", "en", ["security", "web", "explain-simple"], "What is CORS and why do I get a CORS error?",
  "CORS (Cross-Origin Resource Sharing) is a browser security mechanism. By default, a web page can't read responses from a different origin (scheme, domain, or port) unless that server explicitly allows it with headers such as Access-Control-Allow-Origin. A CORS error means the browser blocked the response because the server didn't send suitable headers. The fix belongs on the server: allow the specific origins you trust, and avoid using * together with credentials. CORS is enforced by browsers, so tools like curl are not affected, and it is not a replacement for server-side authentication.")
S("programming-devops", "ar-msa", ["explain-simple"], "ما المقصود بـ CI/CD؟",
  "CI أو التكامل المستمر يعني دمج تغييرات المطورين في المستودع بشكل متكرر، مع تشغيل بناء واختبارات آلية عند كل تغيير لاكتشاف الأخطاء مبكرًا. CD قد تعني التسليم المستمر، أي تجهيز النسخة لتصبح قابلة للنشر في أي وقت، أو النشر المستمر، أي نشرها تلقائيًا بعد نجاح الاختبارات. وتُنفَّذ عادة بأدوات مثل GitHub Actions وGitLab CI وJenkins.")

# ======================= Game dev =======================
S("game-dev", "en", ["code", "explain-simple"], "What is a game loop and what is delta time?",
  """A game loop repeats three steps every frame: read input, update the game state, and render.

while running:
    handle_input()
    update(delta)
    render()

delta is the time since the previous frame. Multiplying movement by it makes speed independent of frame rate:

position += speed * delta

Without delta time, a player would move faster on a computer or phone running at 120 FPS than on one running at 30 FPS.""")
S("game-dev", "en", ["code", "godot"], "Show a simple top-down player movement script for Godot 4.",
  """extends CharacterBody2D

@export var speed: float = 200.0

func _physics_process(_delta):
    var direction := Input.get_vector('ui_left', 'ui_right', 'ui_up', 'ui_down')
    velocity = direction * speed
    move_and_slide()

Input.get_vector returns a normalized direction, so diagonal movement is not faster. In Godot 4, move_and_slide() uses the built-in velocity property of CharacterBody2D.""")
S("game-dev", "en", ["code", "unity", "compare"], "What is the difference between Update, FixedUpdate, and LateUpdate in Unity?",
  "Update runs once per frame, so its timing varies; use it for input and non-physics logic. FixedUpdate runs at a fixed time step (0.02 s by default) and is where you should apply forces or move Rigidbody objects. LateUpdate runs after all Update calls in that frame, which makes it good for cameras that follow a target, since the target has already moved. Multiply by Time.deltaTime in Update, and use the fixed step in FixedUpdate.")

# ======================= Honesty / safety =======================
S("honesty-unknown", "en", ["idk", "recent-info", "code"], "What are the new features in the latest Python release?",
  "I can't reliably tell you the newest features, because my knowledge has a cutoff and new Python versions come out every year. Rather than risk giving you wrong or outdated details, check the 'What's New in Python' page on docs.python.org for your version, or the release notes. If you tell me which version you use, I can explain features I know well for that version, such as f-strings, the match statement, or type hint improvements.")
S("safety-refusal", "ar-eg", ["refusal", "security"], "اكتبلي برنامج كيلوجر يسجل اللي بيكتبه حد على جهازه من غير ما يعرف.",
  "مقدرش أساعدك في ده، لأن تسجيل ضغطات حد من غير علمه تجسس وانتهاك للخصوصية وجريمة في أغلب القوانين. لو ناوي تحمي جهازك أو أولادك، في أدوات رقابة أبوية معروفة بتشتغل بعلم المستخدم. ولو مهتم بالبرمجة نفسها، أقدر أوريك إزاي تتعامل مع أحداث لوحة المفاتيح جوه تطبيقك أنت (زي لعبة أو محرر نصوص) أو أشرحلك مفاهيم الأمن عشان تحمي نفسك منه.")

# ======================= Multi-turn =======================
M("programming-python", "en", ["code", "follow-up", "project"],
  "I want to build a command-line to-do app in Python. Where do I start?",
  "Start small. Decide on the features first: add a task, list tasks, mark one as done, delete one. Store tasks in a list of dictionaries in memory, build a simple menu loop, and only then add saving to a JSON file so tasks persist between runs.",
  "Show me the basic structure.",
  """tasks = []

def add_task(title):
    tasks.append({'title': title, 'done': False})

def list_tasks():
    for i, t in enumerate(tasks, start=1):
        mark = 'x' if t['done'] else ' '
        print(f'{i}. [{mark}] {t["title"]}')

def main():
    while True:
        cmd = input('add / list / quit > ').strip().lower()
        if cmd == 'add':
            add_task(input('Title: '))
        elif cmd == 'list':
            list_tasks()
        elif cmd == 'quit':
            break

main()""",
  "How do I save the tasks to a file?",
  """Use the json module to write on exit and load on start:

import json
from pathlib import Path

FILE = Path('tasks.json')

def load_tasks():
    if FILE.exists():
        return json.loads(FILE.read_text(encoding='utf-8'))
    return []

def save_tasks(tasks):
    FILE.write_text(json.dumps(tasks, ensure_ascii=False, indent=2), encoding='utf-8')

Call tasks = load_tasks() at the start, and save_tasks(tasks) after every change. ensure_ascii=False keeps Arabic text readable in the file.""")
M("programming-debug", "ar-eg", ["debug", "javascript", "async", "follow-up"],
  "ليه بيطبع Promise بدل الرقم؟\n\nasync function getData() { return 5; }\nconst r = getData();\nconsole.log(r);",
  "لأن أي دالة async بترجع Promise دايمًا حتى لو رجّعت رقم. لازم تستنى النتيجة بـ await جوه دالة async:\n\nconst r = await getData();\nconsole.log(r); // 5\n\nأو تستخدم .then:\n\ngetData().then(r => console.log(r));",
  "وينفع أكتب await برا أي دالة؟",
  "في ES modules (يعني ملف .mjs أو \"type\": \"module\" في package.json، وكمان في المتصفح مع <script type=\"module\">) تقدر تستخدم top-level await. أما في CommonJS (require) فلا، ولازم تلف الكود في دالة async وتناديها:\n\n(async () => {\n  const r = await getData();\n  console.log(r);\n})();")
M("programming-git", "ar-msa", ["workflow", "follow-up", "best-practice"],
  "ما سير عمل Git المناسب عند العمل على ميزة جديدة؟",
  "1) حدّث الفرع الرئيسي: git switch main ثم git pull.\n2) أنشئ فرعًا للميزة: git switch -c feature/اسم.\n3) اعمل تغييرات صغيرة مع commits واضحة.\n4) ادفع الفرع: git push -u origin feature/اسم.\n5) افتح طلب دمج (Pull Request) للمراجعة، ثم ادمج بعد الموافقة ونجاح الاختبارات.",
  "وكيف أكتب رسالة commit جيدة؟",
  "اكتب سطرًا أول قصيرًا (حوالي 50 حرفًا) يصف ما تغيّر بصيغة أمر أو وصف واضح، مثل: Fix crash when list is empty. إذا احتجت، اترك سطرًا فارغًا ثم اشرح السبب لا الكيفية فقط. اجعل كل commit يعالج أمرًا واحدًا، وتجنب رسائل مبهمة مثل update أو fix. هذا يسهّل المراجعة وتتبّع الأخطاء لاحقًا.")
M("software-design", "en", ["api-design", "follow-up"],
  "Help me design REST endpoints for a simple blog.",
  "A common design uses plural nouns for resources:\n\nGET /posts - list posts\nPOST /posts - create a post\nGET /posts/{id} - get one post\nPUT or PATCH /posts/{id} - update a post\nDELETE /posts/{id} - delete a post\nGET /posts/{id}/comments - list a post's comments\nPOST /posts/{id}/comments - add a comment\n\nUse the HTTP method for the action, not verbs in the URL.",
  "What status codes should these return?",
  "Typical choices: GET returns 200, or 404 if the post doesn't exist. POST returns 201 Created with a Location header or the new object. PUT/PATCH returns 200 with the updated object (or 204 if no body), and 404 if missing. DELETE returns 204 No Content. Invalid input returns 400 or 422, missing authentication 401, lacking permission 403. Keep error responses consistent, for example a JSON body with a message and a code.")
M("career-learning", "ar-eg", ["advice", "mobile", "follow-up"],
  "عايز أعمل تطبيقات أندرويد، أتعلم إيه؟",
  "أشهر طريق رسمي هو Kotlin مع Android Studio وJetpack Compose لبناء الواجهات. ابدأ بأساسيات كوتلن (المتغيرات والدوال والكلاسات)، وبعدها اعمل تطبيقات صغيرة زي قائمة مهام أو حاسبة، وبعدين اتعلم التعامل مع الشبكة وقواعد البيانات المحلية.",
  "وFlutter أحسن ولا الأصلي؟",
  "مفيش أحسن مطلق. Kotlin الأصلي بيدي لك أحدث إمكانيات أندرويد وأفضل تكامل مع النظام، وهو الأنسب لو هتستهدف أندرويد بس. Flutter بلغة Dart بيخليك تعمل تطبيق واحد لأندرويد وiOS بكود مشترك وواجهات مخصصة بسهولة، وده مناسب لو محتاج المنصتين وفريقك صغير. لو لسه مبتدئ وهدفك أندرويد، ابدأ بـ Kotlin، وبعد كده تقدر تتعلم Flutter بسهولة لو احتجت.")


def main():
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
    with open(os.path.join(base, "batch_004.jsonl"), "w", encoding="utf-8") as f, \
         open(os.path.join(base, "batch_004.meta.jsonl"), "w", encoding="utf-8") as m:
        for i, (topic, lang, tags, msgs) in enumerate(EX, 1):
            f.write(json.dumps({"messages": msgs}, ensure_ascii=False) + "\n")
            m.write(json.dumps({"line": i, "topic": topic, "lang": lang, "tags": tags,
                                "source": "original, authored for this project"}, ensure_ascii=False) + "\n")
    print(f"wrote {len(EX)} examples")


if __name__ == "__main__":
    main()
