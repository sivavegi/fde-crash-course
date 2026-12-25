# Lesson 5 · Errors, Files, Modules and Comprehensions

Part of [Course 1: Python](../README.md).


### try / except

Errors in Python are called exceptions, and you catch them with try and except. It's the same idea as try and catch in C#. Always catch a specific exception type, like value error, rather than a bare except. Here, the comma makes the text impossible to convert, so we land in the except block.

```python
raw = "12,500"
try:
    amount = int(raw)
except ValueError as e:
    print("Bad amount:", e)
```

Output:

```
Bad amount: invalid literal for int() with base 10: '12,500'
```

### else, finally and raise

Try has two more optional parts. Else runs only if nothing went wrong. Finally always runs, whether there was an error or not. Here's the subtle part: finally runs before the function actually returns. So we see ok, then done, and only then does the outer print show forty two. To throw your own exception, use raise, with no new keyword.

```python
def parse(raw):
    try:
        value = int(raw)
    except ValueError:
        return None
    else:
        print("ok")
        return value
    finally:
        print("done")

print(parse("42"))
```

Output:

```
ok
done
42
```

### Common exceptions

Here are the exceptions you'll see most often. Value error means the right type, but a bad value. Type error means the wrong type entirely, like adding text to a number. Key error is a missing dictionary key, index error is reaching past the end of a list, and file not found error is exactly what it sounds like.

| Exception | Example |
| --- | --- |
| ValueError | int("abc") |
| TypeError | "a" + 5 |
| KeyError | loan["missing"] |
| IndexError | [1, 2][5] |
| FileNotFoundError | open("nope.txt") |

### Reading and writing files

To read a file, use open inside a with block. With closes the file automatically when the block ends, just like using in C#. Looping over the file gives you one line at a time. Opening with w writes a new file, and a appends to an existing one. Write doesn't add a new line for you. For a quick read, the pathlib module has a handy read text method.

```python
with open("loans.txt") as f:
    for line in f:
        print(line.strip())

with open("report.txt", "w") as f:
    f.write("Total: $4,250\n")

from pathlib import Path
text = Path("memo.txt").read_text()
```

### CSV and JSON files

For CSV files, use the csv module's dict reader. Each row comes back as a dictionary, and every value is a string, so convert numbers yourself. Never split CSV lines on commas by hand, because quoted values can contain commas. For JSON files, use load and dump. The versions ending in s work with strings instead of files.

```python
import csv, json

with open("loans.csv") as f:
    for row in csv.DictReader(f):
        print(row["id"], row["amount"])   # values are strings

with open("loans.json") as f:
    loans = json.load(f)        # load: file   ·  loads: string

with open("out.json", "w") as f:
    json.dump(loans, f, indent=2)
```

### Modules and packages

Any Python file is a module, and the file name becomes its namespace. You can import the whole module, or just the names you need with from. As gives a module a shorter alias. A package is a folder of modules, and dots follow the folders. And this if statement runs code only when the file is run directly, not when it's imported.

```python
import loan_math                        # loan_math.monthly_interest()
from loan_math import monthly_interest  # monthly_interest()
import pandas as pd                     # alias
from loans.models import Loan           # package: folder.file

if __name__ == "__main__":
    run_tests()     # only when run directly
```

### pip and virtual environments

Pip is Python's package manager, like NuGet or npm. Each project should have its own virtual environment, similar to node modules. The order matters. First create it, then activate it, and only then install packages. Pip freeze saves your package list, and install dash r restores it on another machine.

```python
python -m venv .venv          # 1. create
.venv\Scripts\activate        # 2. activate (Windows)
pip install requests          # 3. install
pip freeze > requirements.txt
pip install -r requirements.txt
```

> ('Order: create, then activate, then install', '#38bdf8', 0)

### List comprehensions

Comprehensions let you build a new collection in one line. This one is like select in LINQ. It takes the id from every loan. Add an if at the end, and it becomes select plus where. Curly braces with a colon build a dictionary instead. Inside a function call, like sum, you can drop the square brackets. And any and all check whether some or every item matches.

| Code | Result |
| --- | --- |
| `loans = [{"id": "A", "amt": 500}, {"id": "B", "amt": 0}]` | `` |
| `[l["id"] for l in loans]` | `['A', 'B']` |
| `[l["id"] for l in loans if l["amt"] > 0]` | `['A']` |
| `{l["id"]: l["amt"] for l in loans}` | `{'A': 500, 'B': 0}` |
| `sum(l["amt"] for l in loans)` | `500` |
| `any(l["amt"] == 0 for l in loans)` | `True` |

### Recap

Let's recap. Catch specific exceptions, and use else and finally when you need them. Remember that finally runs before the return completes. With blocks close files for you. CSV values arrive as strings, and json handles JSON files. Create, activate, then install. And comprehensions replace most LINQ queries. Next, lesson six, the last one: type hints, Pydantic, HTTP and async.

- try / except SpecificError; else and finally
- finally runs before the function returns
- with open(...) closes files for you
- csv.DictReader rows are strings; json load/dump
- venv: create, activate, then pip install
- [x for x in items if cond] replaces Select/Where
