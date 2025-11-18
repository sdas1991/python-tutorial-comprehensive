# Module 05: Data Structures

## Overview
Master Python's built-in data structures: lists, tuples, sets, and dictionaries. Learn how they compare to Java and Kotlin collections.

## Learning Objectives
- Work with lists (like ArrayList/MutableList)
- Understand tuples (immutable sequences)
- Use sets for unique collections
- Master dictionaries (like HashMap/Map)
- Choose the right data structure
- Understand performance characteristics

## Lists

Python's list is similar to ArrayList (Java) or MutableList (Kotlin) - dynamic, mutable, ordered collection.

### Creating Lists

```python
# Empty list
empty = []
also_empty = list()

# With initial values
numbers = [1, 2, 3, 4, 5]
mixed = [1, "two", 3.0, True]  # Can mix types!
nested = [[1, 2], [3, 4], [5, 6]]

# From other iterables
chars = list("hello")  # ['h', 'e', 'l', 'l', 'o']
range_list = list(range(5))  # [0, 1, 2, 3, 4]
```

### Java/Kotlin Comparison

**Java:**
```java
ArrayList<Integer> numbers = new ArrayList<>();
numbers.add(1);
numbers.add(2);
numbers.get(0);  // 1
numbers.size();  // 2
```

**Kotlin:**
```kotlin
val numbers = mutableListOf(1, 2, 3)
numbers.add(4)
numbers[0]  // 1
numbers.size  // 4
```

**Python:**
```python
numbers = [1, 2, 3]
numbers.append(4)
numbers[0]  # 1
len(numbers)  # 4
```

### List Operations

```python
fruits = ["apple", "banana", "cherry"]

# Access
first = fruits[0]  # "apple"
last = fruits[-1]  # "cherry" (negative indexing!)

# Slicing
fruits[0:2]  # ["apple", "banana"]
fruits[:2]   # ["apple", "banana"]
fruits[1:]   # ["banana", "cherry"]
fruits[:]    # Shallow copy

# Modify
fruits[1] = "blueberry"

# Add elements
fruits.append("date")  # Add at end
fruits.insert(1, "avocado")  # Insert at index
fruits.extend(["elderberry", "fig"])  # Add multiple

# Remove elements
fruits.remove("apple")  # Remove first occurrence
popped = fruits.pop()  # Remove and return last
popped = fruits.pop(0)  # Remove and return at index
del fruits[0]  # Delete by index
fruits.clear()  # Remove all

# Search
fruits = ["apple", "banana", "cherry"]
"banana" in fruits  # True (membership test)
fruits.index("banana")  # 1 (find index)
fruits.count("apple")  # 1 (count occurrences)

# Sort
numbers = [3, 1, 4, 1, 5]
numbers.sort()  # In-place sort
print(numbers)  # [1, 1, 3, 4, 5]

sorted_numbers = sorted([3, 1, 4])  # Returns new sorted list
numbers.reverse()  # Reverse in-place
```

### List Comprehensions (covered in Module 10)

```python
# Quick preview
squares = [x**2 for x in range(10)]
evens = [x for x in range(10) if x % 2 == 0]
```

## Tuples

Tuples are immutable sequences - once created, cannot be modified.

### Creating Tuples

```python
# Empty tuple
empty = ()
also_empty = tuple()

# Single element (note the comma!)
single = (1,)  # Tuple with one element
not_tuple = (1)  # Just an int!

# Multiple elements
point = (10, 20)
person = ("Alice", 30, "NYC")

# Without parentheses (tuple packing)
coordinates = 10, 20
```

### Why Use Tuples?

1. **Immutability** - data that shouldn't change
2. **Performance** - faster than lists
3. **Dictionary keys** - tuples can be keys, lists cannot
4. **Multiple return values**

```python
def get_user_info():
    return "Alice", 30, "NYC"  # Returns tuple

name, age, city = get_user_info()  # Tuple unpacking
```

### Tuple Operations

```python
point = (10, 20, 30)

# Access (same as list)
x = point[0]  # 10
y = point[1]  # 20

# Slicing
point[0:2]  # (10, 20)

# Cannot modify!
# point[0] = 5  # TypeError!

# But can create new tuple
new_point = (5,) + point[1:]  # (5, 20, 30)

# Methods
point.count(10)  # 1
point.index(20)  # 1

# Convert to list and back
as_list = list(point)
back_to_tuple = tuple(as_list)
```

### Named Tuples

```python
from collections import namedtuple

# Like a lightweight class
Point = namedtuple('Point', ['x', 'y'])
p = Point(10, 20)

print(p.x)  # 10 (by name)
print(p[0])  # 10 (by index)

# Immutable
# p.x = 30  # AttributeError!

# With defaults (Python 3.7+)
Point = namedtuple('Point', ['x', 'y'], defaults=[0, 0])
p = Point()  # Point(x=0, y=0)
```

## Sets

Unordered collection of unique elements - like HashSet in Java/Kotlin.

### Creating Sets

```python
# Empty set
empty = set()  # Note: {} creates an empty dict, not set!

# With elements
numbers = {1, 2, 3, 4, 5}
mixed = {1, "two", 3.0}

# From iterable
chars = set("hello")  # {'h', 'e', 'l', 'o'} - duplicates removed!
unique_numbers = set([1, 2, 2, 3, 3, 3])  # {1, 2, 3}
```

### Set Operations

```python
fruits = {"apple", "banana", "cherry"}

# Add/Remove
fruits.add("date")
fruits.remove("banana")  # Raises KeyError if not found
fruits.discard("banana")  # No error if not found
popped = fruits.pop()  # Remove and return arbitrary element

# Membership
"apple" in fruits  # True

# Size
len(fruits)
```

### Set Mathematics

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# Union
a | b  # {1, 2, 3, 4, 5, 6}
a.union(b)

# Intersection
a & b  # {3, 4}
a.intersection(b)

# Difference
a - b  # {1, 2}
a.difference(b)

# Symmetric difference
a ^ b  # {1, 2, 5, 6}
a.symmetric_difference(b)

# Subset/Superset
{1, 2}.issubset({1, 2, 3})  # True
{1, 2, 3}.issuperset({1, 2})  # True
```

### Practical Uses

```python
# Remove duplicates
numbers = [1, 2, 2, 3, 3, 3, 4]
unique = list(set(numbers))

# Find common elements
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
common = set(list1) & set(list2)  # {3, 4}
```

## Dictionaries

Key-value pairs - like HashMap (Java) or Map (Kotlin).

### Creating Dictionaries

```python
# Empty dictionary
empty = {}
also_empty = dict()

# With initial values
person = {
    "name": "Alice",
    "age": 30,
    "city": "NYC"
}

# Using dict() constructor
person = dict(name="Alice", age=30, city="NYC")

# From list of tuples
pairs = [("name", "Alice"), ("age", 30)]
person = dict(pairs)
```

### Dictionary Operations

```python
person = {"name": "Alice", "age": 30}

# Access
name = person["name"]  # "Alice"
name = person.get("name")  # "Alice"
name = person.get("email", "N/A")  # "N/A" (default if not found)

# Add/Update
person["email"] = "alice@example.com"  # Add new key
person["age"] = 31  # Update existing
person.update({"city": "LA", "age": 32})  # Update multiple

# Remove
del person["email"]  # Remove key
age = person.pop("age")  # Remove and return
person.clear()  # Remove all

# Membership
"name" in person  # True (checks keys)
"Alice" in person.values()  # True (check values)

# Size
len(person)
```

### Dictionary Views

```python
person = {"name": "Alice", "age": 30, "city": "NYC"}

# Get keys
keys = person.keys()  # dict_keys(['name', 'age', 'city'])

# Get values
values = person.values()  # dict_values(['Alice', 30, 'NYC'])

# Get items (key-value pairs)
items = person.items()  # dict_items([('name', 'Alice'), ...])

# Iterate
for key in person:
    print(key)

for value in person.values():
    print(value)

for key, value in person.items():  # Most common
    print(f"{key}: {value}")
```

### Default Dictionaries

```python
from collections import defaultdict

# Regular dict - KeyError if key doesn't exist
counts = {}
# counts["apple"] += 1  # KeyError!

# defaultdict - auto-creates missing keys
counts = defaultdict(int)  # Default value: 0
counts["apple"] += 1  # Works! Creates "apple": 0, then adds 1

# Group items
from collections import defaultdict
groups = defaultdict(list)
groups["fruits"].append("apple")
groups["fruits"].append("banana")
print(groups)  # {"fruits": ["apple", "banana"]}
```

### Counter

```python
from collections import Counter

# Count occurrences
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
counts = Counter(words)
print(counts)  # Counter({'apple': 3, 'banana': 2, 'cherry': 1})

# Most common
counts.most_common(2)  # [('apple', 3), ('banana', 2)]

# Arithmetic operations
c1 = Counter(a=3, b=1)
c2 = Counter(a=1, b=2)
c1 + c2  # Counter({'a': 4, 'b': 3})
c1 - c2  # Counter({'a': 2})
```

## Choosing the Right Data Structure

| Need | Use | Why |
|------|-----|-----|
| Ordered sequence | List | Dynamic, mutable |
| Immutable sequence | Tuple | Fast, can be dict key |
| Unique elements | Set | Fast membership testing |
| Key-value mapping | Dict | Fast lookup by key |
| FIFO queue | deque | Fast append/pop from both ends |
| Priority queue | heapq | Efficient min/max operations |

## Performance Characteristics

### List
- Access by index: O(1)
- Append: O(1) amortized
- Insert at beginning: O(n)
- Search: O(n)

### Tuple
- Same as list, but immutable
- Slightly faster than list

### Set
- Add: O(1) average
- Remove: O(1) average
- Membership test: O(1) average

### Dictionary
- Access: O(1) average
- Insert: O(1) average
- Delete: O(1) average

## Advanced Collections

```python
from collections import deque, OrderedDict, ChainMap

# Deque - double-ended queue
q = deque([1, 2, 3])
q.append(4)  # Add right: [1, 2, 3, 4]
q.appendleft(0)  # Add left: [0, 1, 2, 3, 4]
q.pop()  # Remove right: 4
q.popleft()  # Remove left: 0

# OrderedDict - maintains insertion order (Python 3.7+: regular dict is ordered too)
from collections import OrderedDict
ordered = OrderedDict()
ordered['a'] = 1
ordered['b'] = 2

# ChainMap - combine multiple dicts
defaults = {'color': 'red', 'user': 'guest'}
env = {'user': 'admin'}
combined = ChainMap(env, defaults)
print(combined['user'])  # 'admin' (from env)
print(combined['color'])  # 'red' (from defaults)
```

## Best Practices

1. **Use the right data structure**
   - List: ordered, duplicate elements
   - Set: unique elements, fast membership
   - Dict: key-value lookup

2. **List comprehensions over loops**
   ```python
   # Good
   squares = [x**2 for x in range(10)]

   # Less Pythonic
   squares = []
   for x in range(10):
       squares.append(x**2)
   ```

3. **Use get() for safe dict access**
   ```python
   # Good
   value = my_dict.get("key", default_value)

   # Can raise KeyError
   value = my_dict["key"]
   ```

4. **Use sets for membership testing**
   ```python
   # Fast - O(1)
   if item in my_set:
       pass

   # Slow - O(n)
   if item in my_list:
       pass
   ```

---

**Previous:** [Module 04: Functions](../module_04_functions/README.md)
**Next:** [Module 06: Object-Oriented Programming](../module_06_oop/README.md)
