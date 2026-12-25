# Python Fundamentals Reference

December 2026

Every Python concept from Course 1 (Python) of the FDE course, each with a
one-line description and an example, compared with C#/TypeScript where
that helps.

## Lesson 1 – Values, types and formatting

**Running Python**: run a file with python file.py, or type python for
an interactive prompt (REPL). No Main, no compile step: the file runs
top to bottom.

\# day1.py  
print("Hello, FDE")

**Printing**: print() writes any values to the console, separated by a
space.

print("Loans:", 42) \# Loans: 42  
print("a", "b", sep="-") \# a-b  
print("same line", end="") \# no newline

**Comments**: \# starts a comment. No // or /\* \*/.

\# This is a comment

**Syntax basics**: no semicolons, no braces; indentation (4 spaces)
defines blocks; names are case-sensitive.

**Variables**: created by assignment, with no type keyword. Use
snake_case.

borrower = "Acme Corp"  
loan_amount = 1250000  
is_active = True \# capital T  
collateral = None \# Python's null

**type()**: shows a value's type; useful in the REPL.

type(7.25) \# \<class 'float'\>

**Assignment tricks**: several at once, swapping, and +=. There is no
++.

a, b = 1, 2  
a, b = b, a \# swap  
count += 1

**Constants**: ALL_CAPS by convention only; Python doesn't enforce them.

MAX_LOAN = 5_000_000

**int**: whole numbers with no size limit. Underscores are only for
readability.

500_000 == 500000 \# True

**float**: approximate decimals, like C#'s double.

0.1 + 0.2 \# 0.30000000000000004

**Arithmetic**: / always gives a float; // is integer division; % is the
remainder; \*\* is power.

10 / 2 \# 5.0  
7 // 2 \# 3  
7 % 2 \# 1  
2 \*\* 10 \# 1024

**round()**: banker's rounding; an exact half goes to the nearest even
number.

round(2.5) \# 2  
round(3.5) \# 4

**Decimal**: exact numbers for money. Create from a string, and never
mix with float.

from decimal import Decimal  
amount = Decimal("1250000")  
rate = Decimal("0.0725")  
interest = (amount \* rate).quantize(Decimal("0.01")) \# 90625.00

**Comparisons**: ==, !=, \<, \>=, and chaining.

500_000 \<= amount \<= 5_000_000

**Strings**: single or double quotes; triple quotes for multi-line text.

note = "It's approved"  
memo = """Line 1  
Line 2"""

**f-strings**: put expressions inside {}, like C#'s \$"...".

f"{name} borrowed {amount}"  
f"{amount=}" \# amount=1250000 (debug)

**Format codes**: go after a colon inside the braces.

| Code  | Input   | Output    |
|-------|---------|-----------|
| :,    | 1250000 | 1,250,000 |
| :,.2f | 90625   | 90,625.00 |
| :.2%  | 0.0725  | 7.25%     |
| :\>10 | 'Acme'  | ' Acme'   |

**Indexing and slicing**: positions start at 0; negative counts from the
end; the slice end is excluded.

code = "LN-2025-0107"  
code\[0\] \# 'L'  
code\[-4:\] \# '0107'  
code\[3:7\] \# '2025'

**String methods**: each returns a new string, because strings are
immutable.

" Acme ".strip() \# 'Acme'  
"acme".upper() \# 'ACME'  
"LN-1".replace("-", "") \# 'LN1'  
"a-b-c".split("-") \# \['a', 'b', 'c'\]  
"-".join(\["a", "b"\]) \# 'a-b'  
"2024" in code \# True  
len(code) \# 12

**Conversion**: int(), float(), str(), Decimal(). Python never converts
for you.

int("42") + 1 \# 43  
"Total: " + str(5) \# 'Total: 5'  
int(" \$1,250,000 ".strip().replace("\$", "").replace(",", "")) \#
1250000  
int(7.9) \# 7 (cuts, doesn't round)

**Truthiness**: 0, "", None and empty collections are falsy; everything
else is truthy.

bool("") \# False  
bool("0") \# True  
bool(\[\]) \# False  
bool(\[0\]) \# True

**isinstance()**: checks a type in code, like C#'s is.

isinstance(42, int) \# True

**input()**: reads keyboard text and always returns a string.

amount = int(input("Amount: "))

## Lesson 2 – Conditions and loops

**if / elif / else**: no parentheses, a colon at the end, and an
indented block. It’s elif, not else if; the first true branch wins.

if amount \> 5_000_000:  
tier = "Tier 1"  
elif amount \> 1_000_000:  
tier = "Tier 2"  
else:  
tier = "Tier 3"

**Indentation is syntax**: lines at the same indent form one block.
Moving an else by 4 spaces changes which statement it belongs to.

**No block scope**: a variable set inside an if exists after it, but
only if that branch ran, so set a default first.

tier = "Standard"  
if amount \> 1_000_000:  
tier = "Large"

**pass**: a placeholder for an empty block.

if amount \> 0:  
pass \# TODO

**and / or / not**: words instead of &&, \|\|, !. They short-circuit, so
put safety checks first.

if loan is not None and loan.amount \> 0:  
...

**in / not in**: membership in a collection or a substring check, like
.Contains().

if status in ("Delinquent", "Default"):  
...  
if "LN-" in loan_id:  
...

**is None**: the standard way to test for None.

if collateral is None:  
...

**Conditional expression**: Python’s ternary, written value-if-true,
condition, value-if-false.

tier = "Large" if amount \> 1_000_000 else "Standard"

**match**: Python’s switch (3.10+); no fall-through, \_ is the default.

match status:  
case "Active":  
...  
case "Delinquent" \| "Default":  
...  
case \_:  
...

**for**: always a foreach over items.

for status in statuses:  
print(status)

**range()**: produces numbers; the end is excluded.

range(5) \# 0, 1, 2, 3, 4  
range(1, 6) \# 1 to 5  
range(0, 10, 2) \# 0, 2, 4, 6, 8

**Accumulating**: start empty or at zero, and build up in the loop.

total = 0  
for amount in amounts:  
total += amount

**\_ for unused variables**: by convention.

for \_ in range(3):  
print("Retrying...")

**while**: loops while a condition is true. Stop a runaway loop with
Ctrl + C.

while balance \> 0:  
balance -= payment  
months += 1

**break / continue**: break leaves the loop; continue skips to the next
item.

for amount in amounts:  
if amount \<= 0:  
continue  
if amount \> LIMIT:  
break

**while True + break**: Python’s do-while and retry pattern; always cap
the attempts.

attempts = 0  
while True:  
attempts += 1  
if call_api() or attempts \>= 5:  
break

**for ... else**: the else runs only if the loop finished without break.
It lines up with for, not with if.

for loan_id in loan_ids:  
if loan_id == "LN-999":  
break  
else:  
print("Not found")

**enumerate()**: gives the position and the item together. Always needed
for for i, x in ....

for row, loan_id in enumerate(loan_ids, start=1):  
print(row, loan_id)

**zip()**: walks two lists side by side; stops at the shorter one unless
strict=True.

for borrower, amount in zip(borrowers, amounts, strict=True):  
print(borrower, amount)

**Built-in aggregates**: sum, max, min, len.

sum(amounts); max(amounts); min(amounts); len(amounts)

## Lesson 3 – Collections

**list**: an ordered, changeable collection, like List\<T\>. Indexing
and slicing work as on strings.

amounts = \[250000, 1200000, 80000\]  
amounts\[0\] \# 250000  
amounts\[-1\] \# 80000  
amounts\[0\] = 300000

**Adding to a list**: append adds one item, extend adds several, insert
adds at a position.

loans.append("LN-002")  
loans.extend(\["LN-003", "LN-004"\])  
loans.insert(0, "LN-000")

**Removing from a list**: by value, by position, or all.

loans.remove("LN-002") \# first match  
last = loans.pop() \# remove and return the last  
del loans\[0\]  
loans.clear()

**Searching a list**: in, .index(), .count().

"Active" in statuses \# True  
statuses.index("Delinquent") \# 1  
statuses.count("Active") \# 2

**Sorting**: .sort() changes the list and returns None; sorted() returns
a new sorted list.

amounts.sort(reverse=True)  
ordered = sorted(amounts)  
\# amounts = amounts.sort() \<- bug: amounts becomes None

**Copying**: assignment copies the reference, not the list.

b = a \# same list  
c = a.copy() \# a real copy

**tuple**: an immutable list; a 1-item tuple needs a trailing comma.

loan = ("LN-001", 250000)  
single = ("LN-001",)

**Unpacking**: assigns several values at once, like C# deconstruction.

loan_id, amount = loan  
first, \*rest = \[1, 2, 3, 4\] \# first=1, rest=\[2, 3, 4\]

**dict**: key-value pairs, like Dictionary\<K,V\>. Keys need quotes;
access uses brackets, not dots.

loan = {"id": "LN-001", "amount": 250000}  
loan\["amount"\] \# 250000  
loan\["rate"\] = 0.065 \# add or update  
del loan\["rate"\]

**Safe dict lookup**: .get() returns None or a default instead of
raising KeyError.

loan.get("rate") \# None  
loan.get("rate", 0.065) \# 0.065

**Looping a dict**: .items() gives key-value pairs; .keys() and
.values() give one side; in checks keys.

for key, value in loan.items():  
print(key, value)  
"amount" in loan \# True

**Counting pattern**: build a dict of counts in one loop.

counts = {}  
for s in statuses:  
counts\[s\] = counts.get(s, 0) + 1  
\# {'Active': 2, 'Default': 1}

**Merging dicts**: like JS spread.

merged = {\*\*defaults, \*\*overrides}  
merged = defaults \| overrides

**Sorting a dict by value**: sort .items() with key=.

sorted(counts.items(), key=lambda pair: pair\[1\], reverse=True)  
\# \[('Active', 2), ('Default', 1)\]

**set**: unique items with fast membership checks, like HashSet\<T\>. An
empty set is set(), because {} is an empty dict.

seen = {"LN-001", "LN-002"}  
seen.add("LN-003")  
unique = set(\["A", "B", "A"\]) \# {'A', 'B'}

**Set operations**: intersection, union, difference. Sets have no order,
so wrap them in sorted() for stable output.

a & b \# in both  
a \| b \# in either  
a - b \# in a only  
sorted(a & b) \# \['LN-2', 'LN-3'\]

**Nested data**: real data is usually a list of dicts, the shape of
JSON.

loans = \[{"id": "LN-001", "amount": 250000, "tags": \["secured"\]}\]  
loans\[0\]\["tags"\]\[0\] \# 'secured'  
f"{loans\[0\]\['id'\]}" \# single quotes inside the f-string

**json.dumps / json.loads**: convert between Python objects and JSON
**strings** (indent=2 pretty-prints).

import json  
text = json.dumps(loans, indent=2)  
data = json.loads(text)

**Which collection**

| Need                                     | Use   |
|------------------------------------------|-------|
| Ordered and changeable                   | list  |
| Fixed group, or returning several values | tuple |
| Lookup by key, JSON-like records         | dict  |
| Uniqueness, fast membership              | set   |

## Lesson 4 – Functions, classes and dataclasses

**def**: defines a function; with no return, it returns None. Define it
before calling it.

def monthly_interest(amount, rate):  
return amount \* rate / 12

**Default arguments**: optional parameters with a fallback value.

def interest(amount, rate, months=12):  
return amount \* rate \* months / 12  
interest(100000, 0.06)

**Keyword arguments**: pass by name, in any order, like C# named
arguments.

interest(rate=0.06, amount=100000, months=6)

**Keyword-only arguments**: parameters after \* must be passed by name.

def approve(loan_id, \*, notify=True): ...  
approve("LN-001", notify=False)

**Returning several values**: return a tuple and unpack it.

def split_payment(payment, interest_due):  
to_interest = min(payment, interest_due)  
return to_interest, payment - to_interest  
  
i, p = split_payment(1500, 400) \# 400, 1100

**The mutable default trap**: a default like \[\] is created once, at
definition time, and shared by every call. Use None.

def add_tag(tag, tags=None):  
if tags is None:  
tags = \[\]  
tags.append(tag)  
return tags

**\*args and \*\*kwargs**: collect extra positional arguments (tuple)
and named arguments (dict); the same symbols spread when calling.

def log(message, \*args, \*\*kwargs): ...  
interest(\*\*{"amount": 100000, "rate": 0.06})

**No overloading**: a second def with the same name replaces the first.
Use defaults instead.

**Functions are values**: pass them around without ().

def by_amount(loan):  
return loan\["amount"\]  
sorted(loans, key=by_amount)

**lambda**: a one-expression unnamed function, like x =\> ....

sorted(loans, key=lambda loan: loan\["amount"\])

**Docstrings**: documentation inside the function; SDKs can turn them
into tool descriptions.

def monthly_interest(amount, rate):  
"""Return one month of simple interest."""

**Scope**: variables assigned in a function are local; avoid global, and
pass values in and return them instead.

**class and \_\_init\_\_**: \_\_init\_\_ is the constructor; self is
this, written as every method’s first parameter; fields are created by
assigning to self.

class LoanAccount:  
def \_\_init\_\_(self, loan_id, balance):  
self.loan_id = loan_id  
self.balance = balance  
  
def pay(self, amount):  
self.balance -= amount  
  
acct = LoanAccount("LN-001", 10000) \# no "new"  
acct.pay(1500)

**\_\_repr\_\_**: like ToString(); it must **return** a string, never
print it.

def \_\_repr\_\_(self):  
return f"LoanAccount({self.loan_id}, balance={self.balance})"

**Private by convention**: \_name means internal; nothing is enforced.

**@property**: a C#-style getter (and setter) accessed without
parentheses.

@property  
def balance(self):  
return self.\_balance

**@classmethod**: often an alternative constructor (factory).

@classmethod  
def from_dict(cls, data):  
return cls(data\["id"\], data\["amount"\])

**@staticmethod**: a function grouped inside a class, with no self.

**Inheritance**: (Base) instead of : Base; call the parent constructor
with super().

class TermLoan(LoanAccount):  
def \_\_init\_\_(self, loan_id, balance, months):  
super().\_\_init\_\_(loan_id, balance)  
self.months = months

**Dunder methods**: Python’s overrides.

| Method                     | C# equivalent | Used by    |
|----------------------------|---------------|------------|
| \_\_repr\_\_ / \_\_str\_\_ | ToString()    | print(obj) |
| \_\_eq\_\_                 | Equals()      | ==         |
| \_\_lt\_\_                 | CompareTo()   | sorting    |
| \_\_len\_\_                | Count         | len(obj)   |

**@dataclass**: writes \_\_init\_\_, \_\_repr\_\_ and \_\_eq\_\_ for
you, like a C# record. Fields with defaults go last.

from dataclasses import dataclass, field  
  
@dataclass  
class Loan:  
loan_id: str  
amount: int  
status: str = "Active"  
tags: list\[str\] = field(default_factory=list)  
  
a = Loan("LN-001", 500)  
print(a) \# Loan(loan_id='LN-001', amount=500, status='Active',
tags=\[\])  
a == Loan("LN-001", 500) \# True: compares values

**Dataclass options**: frozen=True makes it immutable; \_\_post_init\_\_
runs validation after construction; asdict() converts to a dict.

@dataclass(frozen=True)  
class Rate:  
value: float

**Dict vs object access**: dicts use brackets, objects use dots.

item\["amount"\] \# dict  
loan.amount \# object

## Lesson 5 – Exceptions, files, modules and comprehensions

**try / except**: catch errors, like try/catch. Catch specific
exceptions; never a bare except:.

try:  
amount = int(raw)  
except ValueError as e:  
print(f"Bad amount: {e}")

**Several exceptions at once**

except (ValueError, TypeError) as e:  
...

**else / finally**: else runs only if nothing was raised; finally always
runs.

try:  
...  
except ValueError:  
...  
else:  
...  
finally:  
...

**raise**: throws an exception, with no new.

raise ValueError("Payment must be positive")

**Common exceptions**

| Exception         | When                                    |
|-------------------|-----------------------------------------|
| ValueError        | Right type, bad value: int("abc")       |
| TypeError         | Wrong type: "a" + 5                     |
| KeyError          | Missing dict key                        |
| IndexError        | Past the end of a list                  |
| AttributeError    | obj.nope, or a method typo like .relace |
| FileNotFoundError | Opening a missing file                  |
| ZeroDivisionError | Dividing by zero                        |

**The safe parser pattern**: Python's answer to int.TryParse.

def parse_amount(raw: str) -\> int \| None:  
try:  
return int(raw.strip().replace("\$", "").replace(",", ""))  
except ValueError:  
return None

**Reading a file**: with closes the file automatically, like using.

with open("loans.txt") as f:  
text = f.read()  
  
with open("loans.txt") as f:  
for line in f:  
print(line.strip())

**Writing a file**: "w" replaces, "a" appends; write() adds no newline.

with open("report.txt", "w") as f:  
f.write("Total: \$4,930,000\n")

**pathlib**: a shortcut for paths and quick reads.

from pathlib import Path  
text = Path("memo.txt").read_text()

**CSV with DictReader**: each row is a dict, every value is a string,
and quoted commas are handled correctly. Never split(",") CSV.

import csv  
with open("loans.csv") as f:  
for line_num, row in enumerate(csv.DictReader(f), start=2):  
print(line_num, row\["amount"\])

**JSON files**: load/dump work with **files**; loads/dumps (s for
string) work with **strings**.

import json  
with open("loans.json") as f:  
loans = json.load(f)  
with open("out.json", "w") as f:  
json.dump(loans, f, indent=2)

**The messy-file pattern**: keep good rows, record bad ones, and store
the parsed value back before saving.

for line_num, row in enumerate(csv.DictReader(f), start=2):  
amount = parse_amount(row\["amount"\])  
if amount is None:  
bad_lines.append(line_num)  
else:  
row\["amount"\] = amount  
good.append(row)

**Modules**: any .py file can be imported; the file is the namespace.

import loan_math \# loan_math.monthly_interest()  
from loan_math import monthly_interest \# monthly_interest()  
import pandas as pd \# alias

**from X import Y**: only for something **inside** X. from json import
json is an ImportError; use import json.

**\_\_name\_\_ == "\_\_main\_\_"**: code that runs only when the file is
run directly, not when it's imported.

if \_\_name\_\_ == "\_\_main\_\_":  
run_tests()

**Packages**: a folder of modules (with \_\_init\_\_.py); dots follow
the folders.

from loans.models import Loan

**Useful standard library**: decimal, datetime, json, csv, pathlib, os
(environment variables), collections.

from collections import Counter  
Counter(\["Active", "Default", "Active"\]) \# Counter({'Active': 2,
'Default': 1})

**pip**: Python's NuGet/npm; packages come from PyPI.

pip install requests  
pip freeze \> requirements.txt  
pip install -r requirements.txt

**Virtual environment**: per-project packages, like node_modules. Order:
create, then activate, then install. Add .venv/ to .gitignore.

python -m venv .venv  
.venv\Scripts\activate (Windows)  
source .venv/bin/activate (Mac / Linux)  
pip install -r requirements.txt

**uv**: a faster modern tool that manages the venv and packages
together.

uv init loan-ops  
uv add fastapi  
uv run main.py

**List comprehension**: Select + Where in one line. The square brackets
are required.

\[loan\["id"\] for loan in loans if loan\["amount"\] \> 0\]

**Dict and set comprehensions**

{loan\["id"\]: loan\["amount"\] for loan in loans} \# dict  
{loan\["borrower"\] for loan in loans} \# set

**Generator expression with sum / any / all**: no brackets inside a
function call.

sum(l\["amount"\] for l in loans if l\["amount"\] \> 0)  
any(l\["status"\] == "Default" for l in loans)  
all(l\["amount"\] \> 0 for l in loans)

**max / min / sorted with key=**: compare by a field, get the whole item
back. key= must be written out.

max(loans, key=lambda l: l\["amount"\])  
sorted(loans, key=lambda l: l\["amount"\], reverse=True)

**LINQ cheat sheet**

| C# LINQ               | Python                                 |
|-----------------------|----------------------------------------|
| .Select(x =\> f(x))   | \[f(x) for x in items\]                |
| .Where(x =\> cond)    | \[x for x in items if cond\]           |
| .ToDictionary(...)    | {k: v for x in items}                  |
| .Distinct()           | set(items)                             |
| .Sum(x =\> x.A)       | sum(x.a for x in items)                |
| .Any(...) / .All(...) | any(...) / all(...)                    |
| .Count(x =\> cond)    | sum(1 for x in items if cond)          |
| .OrderBy(x =\> x.A)   | sorted(items, key=lambda x: x.a)       |
| .MaxBy(x =\> x.A)     | max(items, key=lambda x: x.a)          |
| .FirstOrDefault(...)  | next((x for x in items if cond), None) |
| .Take(3)              | items\[:3\]                            |

**When not to use a comprehension**: if it doesn't fit on one line or
needs several conditions, write a normal loop.

## Lesson 6 – Type hints, Pydantic, HTTP and async

**Type hints**: TypeScript-style annotations; editors and mypy check
them, but Python itself doesn't enforce them.

def monthly_interest(amount: float, rate: float, months: int = 12) -\>
float:  
return amount \* rate \* months / 12

**Collection types**: the item type goes in brackets.

ids: list\[str\]  
amount_by_id: dict\[str, int\]  
pair: tuple\[str, int\]

**Optional and union**: X \| None is C#'s int?; str \| int means either.

score: int \| None = None

**Literal and Any**: Literal allows only exact values; Any skips type
checking.

from typing import Literal, Any  
status: Literal\["Active", "Default"\]

**-\> None**: returns nothing, like void.

**Older spellings**: List\[str\], Dict\[str, int\] and Optional\[int\]
from typing mean the same as the modern forms.

**Pydantic BaseModel**: a data model validated at run time, like a DTO
plus DataAnnotations.

from pydantic import BaseModel  
  
class Loan(BaseModel):  
loan_id: str  
amount: int  
status: str = "Active"

**Conversion and rejection**: compatible input is converted;
incompatible input raises ValidationError.

Loan(loan_id="LN-001", amount="250000").amount + 1 \# 250001  
Loan(loan_id="LN-002", amount="abc") \# ValidationError

**Catching validation errors**

from pydantic import ValidationError  
try:  
Loan(loan_id="LN-002", amount="abc")  
except ValidationError as e:  
print(e.errors())

**Field rules**: constraints and descriptions on a field.

from pydantic import Field  
  
class Loan(BaseModel):  
amount: int = Field(gt=0)  
rate: float = Field(ge=0, le=0.30)  
loan_id: str = Field(pattern=r"^LN-\d{3}\$")

**@field_validator**: custom cleanup before conversion.

from pydantic import field_validator  
  
class Loan(BaseModel):  
amount: int  
  
@field_validator("amount", mode="before")  
@classmethod  
def clean(cls, v):  
return v.strip().replace("\$", "").replace(",", "") if isinstance(v,
str) else v

**In and out**: build from a dict or JSON, and export to a dict or JSON.

loan = Loan.model_validate({"loan_id": "LN-001", "amount": 250000})  
loan = Loan.model_validate_json('{"loan_id": "LN-001", "amount":
250000}')  
loan.model_dump()  
loan.model_dump_json()

**JSON Schema**: the same format Claude uses for structured output and
tools.

Loan.model_json_schema()

**Dataclass or Pydantic**

| Use        | When                                                           |
|------------|----------------------------------------------------------------|
| @dataclass | Internal data you created and trust                            |
| Pydantic   | Anything from outside: API requests, files, config, LLM output |

**httpx**: HTTP calls; always set a timeout.

import httpx  
r = httpx.get("https://jsonplaceholder.typicode.com/users/1",
timeout=10)  
r.raise_for_status()  
data = r.json()  
httpx.get(url, params={"status": "Active"})  
httpx.post(url, json={"loan_id": "LN-001"})

**HTTP errors**

try:  
...  
except httpx.HTTPStatusError as e:  
print(e.response.status_code)  
except httpx.RequestError as e:  
print("Network problem")

**async / await**: the same idea as C# and JS. Calling an async function
without await gives a coroutine object, not the result.

async def get_name() -\> str:  
async with httpx.AsyncClient() as client:  
r = await client.get(url, timeout=10)  
return r.json()\["name"\]

**asyncio.run()**: starts async code from a script, because there's no
top-level await.

import asyncio  
name = asyncio.run(get_name())

**asyncio.gather()**: runs calls concurrently, like Task.WhenAll;
results come back in request order.

async def main():  
async with httpx.AsyncClient() as client:  
names = await asyncio.gather(\*(fetch_user(client, i) for i in \[1, 2,
3\]))

**Don't block in async code**: use await asyncio.sleep(), never
time.sleep().

| C#              | JS/TS          | Python              |
|-----------------|----------------|---------------------|
| async Task\<T\> | async function | async def ... -\> T |
| Task.WhenAll    | Promise.all    | asyncio.gather      |
| Task.Delay      | setTimeout     | asyncio.sleep       |

## Your mistakes to watch

These are the errors that came up more than once in your exercises and
tests. Read this section right before every test.

| Mistake                        | Wrong                                      | Right                                   |
|--------------------------------|--------------------------------------------|-----------------------------------------|
| Precision without the dot      | {rate:02%}, {x:,2f}                        | {rate:.2%}, {x:,.2f}                    |
| Precision on an int with no f  | {amount:,.2}                               | {amount:,.2f} or {amount:,}             |
| Wrong decimal count            | {rate:.0%} gives 6%                        | {rate:.2%} gives 5.99%                  |
| Index without enumerate        | for i, x in items:                         | for i, x in enumerate(items, start=1):  |
| Percent vs fraction            | amount \* 0.0545 / 100                     | / 100 only when the rate is 5.45        |
| \_\_repr\_\_ prints            | print(f"...")                              | return f"..."                           |
| Forgetting to store            | total + x, or parsing without saving       | total += x; row\["amount"\] = amount    |
| Forgetting to add              | creating an object in a loop, then nothing | loans.append(loan)                      |
| Wrong import                   | from json import json                      | import json                             |
| File vs string JSON            | json.loads(f)                              | json.load(f)                            |
| Missing comprehension brackets | x for x in items if ...                    | \[x for x in items if ...\]             |
| max without key=               | max(loans, lambda l: ...)                  | max(loans, key=lambda l: l\["amount"\]) |
| Bare except                    | except:                                    | except ValueError:                      |
| Shadowing a built-in           | def repr(...), list = ...                  | use a different name                    |
| Decimal from float             | Decimal(0.1)                               | Decimal("0.1")                          |
| Missing await                  | status = get_status()                      | asyncio.run(get_status()) or await      |
| Dict key as literal text       | d\['status'\] += 1                         | d\[loan\['status'\]\] += 1              |
| Typo in a key                  | loan\["amunt"\]                            | loan\["amount"\]                        |

**What these outputs look like**

| Code                                              | Output                                             |
|---------------------------------------------------|----------------------------------------------------|
| print(sorted({"b", "a"}))                         | \['a', 'b'\]: a sorted list                        |
| print({"a": 1})                                   | {'a': 1}: single quotes                            |
| print(Loan("LN-1", 5)) (dataclass)                | Loan(loan_id='LN-1', amount=5)                     |
| Loan("LN-1", 5) == Loan("LN-1", 5) (dataclass)    | True                                               |
| for i, x in \["LN-001", "LN-002"\] (no enumerate) | ValueError: too many values to unpack (expected 2) |

**Habits**

- Run the code before calling it done, and check the output against
  what’s expected.

- Read the full requirement, including file names, which field, and
  exact formats.

- Drop C# habits: no semicolons, snake_case, and else: with no space
  before the colon.
