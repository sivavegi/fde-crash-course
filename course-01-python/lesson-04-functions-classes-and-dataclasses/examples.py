"""Lesson 4 · Functions, Classes and Dataclasses: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# def and return
# ----------------------------------------------------------------------

def monthly_interest(amount, rate, months=12):
    """Return simple interest for one month."""
    return amount * rate / months

print(monthly_interest(120000, 0.06))
print(monthly_interest(120000, 0.06, months=6))

# Output:
#   600.0
#   1200.0

# ----------------------------------------------------------------------
# Keyword arguments
# ----------------------------------------------------------------------

monthly_interest(rate=0.06, amount=120000) # 600.0
def approve(loan_id, *, notify=True): ... # 
approve("LN-001", notify=False)          # 
approve("LN-001", False)                 # TypeError

# ----------------------------------------------------------------------
# Returning several values
# ----------------------------------------------------------------------

def split_payment(payment, interest_due):
    to_interest = min(payment, interest_due)
    return to_interest, payment - to_interest

result = split_payment(1500, 400)
i, p = split_payment(1500, 400)
print(result)
print(i, p)

# Output:
#   (400, 1100)
#   400 1100

# ----------------------------------------------------------------------
# The mutable default trap
# ----------------------------------------------------------------------

def add_tag(tag, tags=[]):      # the list is created once
    tags.append(tag)
    return tags

print(add_tag("late"))
print(add_tag("nsf"))

# Fix: default to None, then create the list inside
def add_tag(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags

# Output:
#   ['late']
#   ['late', 'nsf']

# ----------------------------------------------------------------------
# Functions are values: lambda and key=
# ----------------------------------------------------------------------

loans = [{"id": "A", "amt": 500}, {"id": "B", "amt": 900}] # 
max(loans, key=lambda l: l["amt"])["id"] # 'B'
[l["id"] for l in sorted(loans, key=lambda l: -l["amt"])] # ['B', 'A']

# ----------------------------------------------------------------------
# Classes
# ----------------------------------------------------------------------

class LoanAccount:
    def __init__(self, loan_id, balance):
        self.loan_id = loan_id
        self.balance = balance

    def pay(self, amount):
        self.balance -= amount

    def __repr__(self):
        return f"LoanAccount({self.loan_id}, {self.balance})"

acct = LoanAccount("LN-001", 10000)
acct.pay(1500)
print(acct)

# Output:
#   LoanAccount(LN-001, 8500)

# ----------------------------------------------------------------------
# Inheritance
# ----------------------------------------------------------------------

class TermLoan(LoanAccount):
    def __init__(self, loan_id, balance, months):
        super().__init__(loan_id, balance)
        self.months = months

t = TermLoan("LN-002", 24000, 24)
print(t.balance / t.months)

# Output:
#   1000.0

# ----------------------------------------------------------------------
# Dataclasses
# ----------------------------------------------------------------------

from dataclasses import dataclass

@dataclass
class Loan:
    loan_id: str
    amount: int
    status: str = "Active"

a = Loan("LN-001", 500)
print(a)
print(a == Loan("LN-001", 500))

# Output:
#   Loan(loan_id='LN-001', amount=500, status='Active')
#   True
