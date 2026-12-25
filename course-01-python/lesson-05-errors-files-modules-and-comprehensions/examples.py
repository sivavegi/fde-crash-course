"""Lesson 5 · Errors, Files, Modules and Comprehensions: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# try / except
# ----------------------------------------------------------------------

raw = "12,500"
try:
    amount = int(raw)
except ValueError as e:
    print("Bad amount:", e)

# Output:
#   Bad amount: invalid literal for int() with base 10: '12,500'

# ----------------------------------------------------------------------
# else, finally and raise
# ----------------------------------------------------------------------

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

# Output:
#   ok
#   done
#   42

# ----------------------------------------------------------------------
# Reading and writing files
# ----------------------------------------------------------------------

with open("loans.txt") as f:
    for line in f:
        print(line.strip())

with open("report.txt", "w") as f:
    f.write("Total: $4,250\n")

from pathlib import Path
text = Path("memo.txt").read_text()

# ----------------------------------------------------------------------
# CSV and JSON files
# ----------------------------------------------------------------------

import csv, json

with open("loans.csv") as f:
    for row in csv.DictReader(f):
        print(row["id"], row["amount"])   # values are strings

with open("loans.json") as f:
    loans = json.load(f)        # load: file   ·  loads: string

with open("out.json", "w") as f:
    json.dump(loans, f, indent=2)

# ----------------------------------------------------------------------
# Modules and packages
# ----------------------------------------------------------------------

import loan_math                        # loan_math.monthly_interest()
from loan_math import monthly_interest  # monthly_interest()
import pandas as pd                     # alias
from loans.models import Loan           # package: folder.file

if __name__ == "__main__":
    run_tests()     # only when run directly

# ----------------------------------------------------------------------
# pip and virtual environments
# ----------------------------------------------------------------------

python -m venv .venv          # 1. create
.venv\Scripts\activate        # 2. activate (Windows)
pip install requests          # 3. install
pip freeze > requirements.txt
pip install -r requirements.txt

# ----------------------------------------------------------------------
# List comprehensions
# ----------------------------------------------------------------------

loans = [{"id": "A", "amt": 500}, {"id": "B", "amt": 0}] # 
[l["id"] for l in loans]                 # ['A', 'B']
[l["id"] for l in loans if l["amt"] > 0] # ['A']
{l["id"]: l["amt"] for l in loans}       # {'A': 500, 'B': 0}
sum(l["amt"] for l in loans)             # 500
any(l["amt"] == 0 for l in loans)        # True
