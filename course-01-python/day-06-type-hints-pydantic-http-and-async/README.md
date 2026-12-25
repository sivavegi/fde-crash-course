# Day 6 · Type Hints, Pydantic, HTTP and async

Part of [Course 1: Python](../README.md).


### Type hints

Type hints look a lot like TypeScript annotations. A colon after a parameter gives its type, and an arrow gives the return type. Collections put the item type in square brackets, like list of str, or dict of str to int. Int, vertical bar, None means the value may be missing, like a nullable int in C#. And arrow None means the function returns nothing, like void. One important difference: Python itself doesn't enforce hints. Your editor and tools like mypy check them.

```python
def monthly_interest(amount: float, rate: float, months: int = 12) -> float:
    return amount * rate / months

ids: list[str] = ["LN-001", "LN-002"]
amount_by_id: dict[str, int] = {"LN-001": 250000}
score: int | None = None

def log(msg: str) -> None: ...
```

> ('Hints are checked by your editor, not by Python at run time', '#38bdf8', 0)

### Pydantic: validated models

When data comes from outside your program, you want it checked at run time. That's what Pydantic does. You describe a model with type hints, much like a DTO with data annotations. If the input can be converted, Pydantic converts it. The string two hundred fifty thousand becomes a real integer. If it can't be converted, you get a validation error that explains exactly what's wrong.

```python
from pydantic import BaseModel, ValidationError

class Loan(BaseModel):
    loan_id: str
    amount: int
    status: str = "Active"

print(Loan(loan_id="LN-001", amount="250000").amount + 1)
try:
    Loan(loan_id="LN-002", amount="abc")
except ValidationError as e:
    print(e.errors()[0]["msg"])
```

Output:

```
250001
Input should be a valid integer, unable to parse string as an integer
```

### Field rules, and data in and out

Field adds rules to a field. Here, the id must match a pattern, the amount must be greater than zero, and the rate must be between zero and thirty percent. Model validate builds a model from a dictionary. Model dump goes back to a dictionary, or to JSON text. And model JSON schema produces the same schema format that AI tools use, which will matter later in the course.

```python
from pydantic import Field

class Loan(BaseModel):
    loan_id: str = Field(pattern=r"^LN-\d{3}$")
    amount: int = Field(gt=0)
    rate: float = Field(ge=0, le=0.30)

loan = Loan.model_validate({"loan_id": "LN-001", "amount": 5000, "rate": 0.07})
loan.model_dump()           # back to a dict
loan.model_dump_json()      # to JSON text
Loan.model_json_schema()    # JSON Schema
```

### Dataclass or Pydantic?

So when do you use which? Dataclasses are great for internal data that your own code creates. Pydantic is for anything that comes from outside, such as API requests, files and configuration, and the output of AI models.

| Use | When |
| --- | --- |
| @dataclass | Internal data you create and trust |
| Pydantic | Data from outside: requests, files, |
|  | config, and AI model output |

### HTTP calls with httpx

To call a web API, use the httpx library. Always set a timeout, so a call can't hang forever. Raise for status turns an error response, like a 404, into an exception. And.json parses the response body into Python objects. Catch status errors and network errors separately, because they need different handling.

```python
import httpx

try:
    r = httpx.get("https://api.example.com/loans/LN-001", timeout=10)
    r.raise_for_status()
    loan = r.json()
except httpx.HTTPStatusError as e:
    print("Server said:", e.response.status_code)
except httpx.RequestError:
    print("Network problem")
```

### async and await

Async in Python works just like async in C# and JavaScript. You write async def, and await anything slow, like a network call. If you call an async function without awaiting it, you don't get the result. You get a coroutine object. In a script, there's no top-level await, so you start async code with asyncio.run. The first print shows the coroutine object, and the second shows the real result.

```python
import asyncio

async def get_status(loan_id: str) -> str:
    await asyncio.sleep(0.1)          # stand-in for a network call
    return f"{loan_id}: current"

print(get_status("LN-001"))           # forgot to await
print(asyncio.run(get_status("LN-001")))
```

Output:

```
<coroutine object get_status at 0x...>
LN-001: current
```

### Running calls together

The real power of async is running many calls at the same time. Asyncio.gather is like Task.when all. It runs them together and waits for all of them. The results come back in the same order you asked for them, even if they finish in a different order. One rule: inside async code, never use time.sleep, because it blocks everything.

```python
async def main():
    ids = ["LN-001", "LN-002", "LN-003"]
    results = await asyncio.gather(*(get_status(i) for i in ids))
    print(results)

asyncio.run(main())
```

Output:

```
['LN-001: current', 'LN-002: current', 'LN-003: current']
```

> ('Use await asyncio.sleep(), never time.sleep(), inside async code', '#fbbf24', 1)

### async across languages

Here's the side by side. Async task of T becomes async def with a return type. Await works the same. When all becomes gather, and Task.delay becomes asyncio.sleep, measured in seconds instead of milliseconds.

| C# | Python |
| --- | --- |
| async Task<T> Get() | async def get() -> T |
| await GetAsync() | await get() |
| Task.WhenAll(...) | asyncio.gather(...) |
| Task.Delay(100) | asyncio.sleep(0.1) |

### Recap

Let's wrap up. Type hints describe your types, and your editor checks them. Pydantic validates data from the outside world, converting what it can and rejecting what it can't. Field rules and model methods handle validation and conversion. With httpx, always set a timeout. Async def and await work like C#, and asyncio.run starts them. And gather runs calls together. Next, on day seven, it's time to test what you've learned.

- Type hints: amount: float, -> float, int | None
- Pydantic converts or rejects outside data
- Field rules, model_validate, model_dump
- httpx: always set a timeout; raise_for_status()
- async def + await; start with asyncio.run()
- asyncio.gather runs calls together
