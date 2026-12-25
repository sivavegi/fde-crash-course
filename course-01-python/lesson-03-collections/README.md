# Lesson 3 · Collections

Part of [Course 1: Python](../README.md).


### The four collections

Here's a quick map from C#. A list is like List of T, and it uses square brackets. A tuple is like a value tuple. It uses parentheses, and it can't be changed. A dict is a dictionary of keys and values, in curly braces. And a set holds unique values, like a hash set.

| C# | Python |
| --- | --- |
| List<T> | list    [1, 2, 3] |
| ValueTuple | tuple   ("LN-1", 500) |
| Dictionary<K,V> | dict    {"id": "LN-1"} |
| HashSet<T> | set     {"A", "B"} |

### Lists

A list is an ordered collection you can change. Indexing works just like strings. Position zero is the first item, and minus one is the last. Len gives you the count, and slices return a new list.

| Code | Result |
| --- | --- |
| `amounts = [250000, 1200000, 80000]` | `` |
| `amounts[0]` | `250000` |
| `amounts[-1]` | `80000` |
| `len(amounts)` | `3` |
| `amounts[1:]` | `[1200000, 80000]` |

### Adding and removing

To add one item, use append. To add several, use extend. Insert puts an item at a specific position. Remove deletes the first matching value, and pop removes the last item and hands it back to you. So we end up with three loans, and pop returned loan four.

```python
loans = ["LN-001"]
loans.append("LN-002")            # add one
loans.extend(["LN-003", "LN-004"]) # add several
loans.insert(0, "LN-000")          # add at a position
loans.remove("LN-002")             # remove by value
last = loans.pop()                 # remove the last item
print(loans, last)
```

Output:

```
['LN-000', 'LN-001', 'LN-003'] LN-004
```

### Sorting and copying

There are two ways to sort. Sorted returns a brand new list. The .sort method changes the list in place and returns None, so never assign its result. Now, copying. Assigning a list to another name doesn't copy it. Both names point to the same list. To get a real copy, call .copy. So when we append fifty through b, a changes too, but the copy c doesn't.

```python
a = [300, 100, 200]
ordered = sorted(a)      # new list; a is unchanged
a.sort(reverse=True)     # sorts a in place, returns None

b = a                    # same list, two names
c = a.copy()             # a real copy
b.append(50)
print(a, c, ordered)
```

Output:

```
[300, 200, 100, 50] [300, 200, 100] [100, 200, 300]
```

### Tuples and unpacking

A tuple is a fixed group of values that can't be changed. Use it for things that belong together. Unpacking pulls the values out into separate names, like deconstruction in C#. A star in front of a name collects whatever is left over, and it always gives you a list. One gotcha: a tuple with one item needs a trailing comma.

| Code | Result |
| --- | --- |
| `loan = ("LN-001", 250000)` | `` |
| `loan_id, amount = loan` | `` |
| `loan_id` | `'LN-001'` |
| `first, *rest = [1, 2, 3, 4]` | `` |
| `rest` | `[2, 3, 4]` |
| `single = ("LN-001",)` | `` |

### Dictionaries

A dictionary maps keys to values. Keys go in quotes, and you read values with square brackets, not dots. Asking for a key that doesn't exist raises a key error. The safe way is .get, which returns None, or a default you choose. The in keyword checks the keys. So asking whether two hundred fifty thousand is in the dictionary gives false, because that's a value, not a key.

| Code | Result |
| --- | --- |
| `loan = {"id": "LN-001", "amount": 250000}` | `` |
| `loan["amount"]` | `250000` |
| `loan.get("rate")` | `None` |
| `loan.get("rate", 0.065)` | `0.065` |
| `"amount" in loan` | `True` |
| `250000 in loan` | `False` |

> ('in checks the keys, not the values', '#38bdf8', 6)

### Looping and counting

Here's a pattern you'll use all the time: counting things with a dictionary. For each status, get the current count, starting from zero, and add one. To loop through a dictionary, use.items, which gives you each key and value together. Notice that Python prints dictionaries with single quotes.

```python
statuses = ["Active", "Late", "Active"]
counts = {}
for s in statuses:
    counts[s] = counts.get(s, 0) + 1
print(counts)

for status, n in counts.items():
    print(status, n)
```

Output:

```
{'Active': 2, 'Late': 1}
Active 2
Late 1
```

### Sets

A set holds unique values, and checking membership is very fast. The ampersand gives you the intersection, the values in both sets. The vertical bar gives you the union, everything in either set. And minus gives you what's in a but not in b. Sets have no order, so we wrap them in sorted for stable output. And turning a list into a set removes duplicates.

| Code | Result |
| --- | --- |
| `a = {"LN-1", "LN-2", "LN-3"}` | `` |
| `b = {"LN-2", "LN-3", "LN-4"}` | `` |
| `sorted(a & b)` | `['LN-2', 'LN-3']` |
| `sorted(a | b)` | `['LN-1', 'LN-2', 'LN-3', 'LN-4']` |
| `sorted(a - b)` | `['LN-1']` |
| `sorted(set(["A", "B", "A"]))` | `['A', 'B']` |

### Nested data and JSON

Real data is usually a list of dictionaries, exactly the shape of JSON. You drill in one step at a time: the first loan, then its tags, then the first tag. The json module converts between Python objects and JSON text. Dumps turns objects into a string. And loads turns a string back into objects.

```python
import json
loans = [{"id": "LN-001", "amount": 250000, "tags": ["secured"]}]

print(loans[0]["tags"][0])
text = json.dumps(loans)
print(type(text))
```

Output:

```
secured
<class 'str'>
```

### Recap

Let's recap. Lists are ordered and changeable. Sorted makes a new list, and .sort changes it in place. Assignment shares a list, so use.copy when you need a copy. Tuples hold fixed values, and unpacking pulls them apart. Dictionaries map keys to values, and in checks the keys. Sets hold unique values, with operators for overlap. And the json module handles JSON text. Next time: functions and classes.

- list: ordered and changeable; sorted() vs .sort()
- b = a shares a list; use .copy() for a copy
- tuple: fixed values; unpack with a, b = t
- dict: [key] or .get(); in checks keys
- set: unique values; & | - for overlap
- json.dumps and json.loads for JSON text
