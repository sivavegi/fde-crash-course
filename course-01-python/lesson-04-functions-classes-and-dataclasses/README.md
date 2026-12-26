# Lesson 4 · Functions, Classes and Dataclasses

Part of [Course 1: Python](../README.md).

In lesson four, we'll organize code into reusable pieces. We'll define functions, look at arguments and return values, build classes, and finish with dataclasses, which save a lot of typing.

### def and return

You define a function with def, then the name, the parameters, and a colon. The text in triple quotes is a docstring. It documents what the function does. Months has a default value of twelve, so you can leave it out when you call it. If a function has no return statement, it returns None. The first call uses the default, and the second passes months by name.

```python
def monthly_interest(amount, rate, months=12):
    """Return simple interest for one month."""
    return amount * rate / months

print(monthly_interest(120000, 0.06))
print(monthly_interest(120000, 0.06, months=6))
```

Output:

```
600.0
1200.0
```

### Keyword arguments

You can pass any argument by name, in any order, just like named arguments in C#. If you put a star in the parameter list, everything after it must be passed by name. That makes calls clearer, because you can't pass a mystery true or false by position.

| Code | Result |
| --- | --- |
| `monthly_interest(rate=0.06, amount=120000)` | `600.0` |
| `def approve(loan_id, *, notify=True): ...` | `` |
| `approve("LN-001", notify=False)` | `` |
| `approve("LN-001", False)` | `TypeError` |

### Returning several values

A function can return several values at once, separated by commas. Behind the scenes, Python packs them into a tuple. If you keep the result as one name, you get the tuple itself. Or you can unpack it straight into separate names.

```python
def split_payment(payment, interest_due):
    to_interest = min(payment, interest_due)
    return to_interest, payment - to_interest

result = split_payment(1500, 400)
i, p = split_payment(1500, 400)
print(result)
print(i, p)
```

Output:

```
(400, 1100)
400 1100
```

### The mutable default trap

Here's a classic Python surprise. A default value is created once, when the function is defined, not on every call. So a default list is shared between calls. The second call still sees late from the first call. The fix is to default to None, and create a fresh list inside the function.

```python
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
```

Output:

```
['late']
['late', 'nsf']
```

### Functions are values: lambda and key=

In Python, functions are values. You can pass them to other functions. A lambda is a small one-line function, like an arrow function in TypeScript. Max with key equals compares the loans by amount, but returns the whole loan, so we ask for its id. Sorted works the same way. Here, a minus sign sorts from largest to smallest.

| Code | Result |
| --- | --- |
| `loans = [{"id": "A", "amt": 500}, {"id": "B", "amt": 900}]` | `` |
| `max(loans, key=lambda l: l["amt"])["id"]` | `'B'` |
| `[l["id"] for l in sorted(loans, key=lambda l: -l["amt"])]` | `['B', 'A']` |

### Classes

Now classes. Dunder init is the constructor. Self is like this in C#, but you write it as the first parameter of every method. Fields are created simply by assigning to self. Dunder repr is like ToString. It must return a string, not print it. You create an object by calling the class. There's no new keyword. After paying fifteen hundred, the balance is eighty five hundred.

```python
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
```

Output:

```
LoanAccount(LN-001, 8500)
```

### Inheritance

To inherit, put the parent class in parentheses, instead of a colon like in C#. Call super, dot dunder init, to run the parent's constructor. The term loan gets everything from loan account, plus its own months field. Twenty four thousand over twenty four months is one thousand point oh.

```python
class TermLoan(LoanAccount):
    def __init__(self, loan_id, balance, months):
        super().__init__(loan_id, balance)
        self.months = months

t = TermLoan("LN-002", 24000, 24)
print(t.balance / t.months)
```

Output:

```
1000.0
```

### Dataclasses

Writing init and repr by hand gets repetitive. The dataclass decorator writes them for you. You just list the fields with their types. Fields with defaults go last. It's very similar to a record in C#. Printing it shows the class name and each field with an equals sign. And two dataclasses with the same values are equal.

```python
from dataclasses import dataclass

@dataclass
class Loan:
    loan_id: str
    amount: int
    status: str = "Active"

a = Loan("LN-001", 500)
print(a)
print(a == Loan("LN-001", 500))
```

Output:

```
Loan(loan_id='LN-001', amount=500, status='Active')
True
```

### Dunder methods

Those double underscore methods are called dunder methods. They're Python's version of overrides. Repr and str control how an object prints. Dunder eq controls double equals, dunder l t controls sorting, and dunder len controls the len function.

| C# | Python |
| --- | --- |
| ToString() | __repr__ / __str__ |
| Equals() | __eq__   (used by ==) |
| CompareTo() | __lt__   (used by sorting) |
| Count | __len__  (used by len) |

### Recap

Let's recap. Functions use def, with optional defaults. You can pass arguments by name, and a star forces it. Several return values come back as a tuple. Don't use a list as a default value. Classes use init, self and repr, and super calls the parent. And dataclasses write the boring parts for you. Next time: errors, files and comprehensions.

- def name(params): with defaults and return
- Pass by name; * makes keyword-only arguments
- Return several values as a tuple
- Never use a list as a default; use None
- Classes: __init__, self, __repr__, super()
- @dataclass writes __init__, __repr__ and __eq__
