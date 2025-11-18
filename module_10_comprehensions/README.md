# Module 10: Comprehensions

## Overview
Master Python's comprehensions - a powerful and Pythonic way to create lists, dictionaries, and sets. This is one of Python's most distinctive features!

## Learning Objectives
- Understand list comprehensions
- Use dictionary and set comprehensions
- Apply filtering with if conditions
- Create nested comprehensions
- Know when to use comprehensions vs loops

## List Comprehensions

### Basic Syntax

**Java:**
```java
List<Integer> squares = new ArrayList<>();
for (int i = 0; i < 10; i++) {
    squares.add(i * i);
}
```

**Kotlin:**
```kotlin
val squares = (0..9).map { it * it }
```

**Python - Traditional Loop:**
```python
squares = []
for i in range(10):
    squares.append(i * i)
```

**Python - List Comprehension:**
```python
squares = [i * i for i in range(10)]
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
```

**Syntax:** `[expression for item in iterable]`

### More Examples

```python
# Convert strings to uppercase
names = ["alice", "bob", "charlie"]
upper_names = [name.upper() for name in names]
# ['ALICE', 'BOB', 'CHARLIE']

# Extract first characters
first_chars = [name[0] for name in names]
# ['a', 'b', 'c']

# String lengths
lengths = [len(name) for name in names]
# [5, 3, 7]

# Method calls
words = ["  hello  ", "  world  "]
cleaned = [word.strip() for word in words]
# ['hello', 'world']
```

### Filtering with if

```python
# Even numbers only
numbers = range(10)
evens = [x for x in numbers if x % 2 == 0]
# [0, 2, 4, 6, 8]

# Filter strings by length
words = ["hi", "hello", "hey", "greetings"]
long_words = [word for word in words if len(word) > 3]
# ['hello', 'greetings']

# Multiple conditions
nums = range(20)
result = [x for x in nums if x % 2 == 0 if x % 3 == 0]
# [0, 6, 12, 18]
```

### if-else in Comprehensions

```python
# Ternary in comprehension
numbers = range(10)
labels = ["even" if x % 2 == 0 else "odd" for x in numbers]
# ['even', 'odd', 'even', 'odd', ...]

# Transform based on condition
prices = [10, 25, 50, 75, 100]
discounted = [p * 0.9 if p > 50 else p for p in prices]
# [10, 25, 50, 67.5, 90.0]
```

### Nested Comprehensions

```python
# Flatten 2D list
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
# [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Create combinations
colors = ["red", "blue"]
sizes = ["S", "M", "L"]
products = [(color, size) for color in colors for size in sizes]
# [('red', 'S'), ('red', 'M'), ('red', 'L'), ('blue', 'S'), ...]

# 2D grid
grid = [[x * y for x in range(3)] for y in range(3)]
# [[0, 0, 0], [0, 1, 2], [0, 2, 4]]
```

## Dictionary Comprehensions

Create dictionaries concisely:

### Basic Syntax

```python
# Syntax: {key_expr: value_expr for item in iterable}

# Square numbers
squares = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# String lengths
words = ["hello", "world", "python"]
lengths = {word: len(word) for word in words}
# {'hello': 5, 'world': 5, 'python': 6}

# Invert dictionary
original = {"a": 1, "b": 2, "c": 3}
inverted = {value: key for key, value in original.items()}
# {1: 'a', 2: 'b', 3: 'c'}
```

### Filtering Dictionaries

```python
# Filter by value
scores = {"Alice": 85, "Bob": 92, "Charlie": 78, "David": 95}
high_scores = {name: score for name, score in scores.items() if score >= 90}
# {'Bob': 92, 'David': 95}

# Filter by key
data = {"name": "Alice", "age": 30, "_internal": "secret", "_id": 123}
public = {k: v for k, v in data.items() if not k.startswith("_")}
# {'name': 'Alice', 'age': 30}
```

### Transforming Dictionaries

```python
# Convert keys to uppercase
original = {"name": "Alice", "city": "NYC"}
upper_keys = {k.upper(): v for k, v in original.items()}
# {'NAME': 'Alice', 'CITY': 'NYC'}

# Apply discount to prices
prices = {"apple": 1.50, "banana": 0.75, "orange": 2.00}
sale_prices = {item: price * 0.9 for item, price in prices.items()}
# {'apple': 1.35, 'banana': 0.675, 'orange': 1.8}
```

## Set Comprehensions

Create sets with comprehensions:

```python
# Syntax: {expression for item in iterable}

# Unique squares
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique_squares = {x**2 for x in numbers}
# {1, 4, 9, 16}

# Unique first letters
words = ["apple", "banana", "apricot", "blueberry", "cherry"]
first_letters = {word[0] for word in words}
# {'a', 'b', 'c'}

# With filtering
numbers = range(20)
even_squares = {x**2 for x in numbers if x % 2 == 0}
# {0, 4, 16, 36, 64, 100, 144, 196, 256, 324}
```

## Generator Expressions

Like comprehensions but create generators (lazy evaluation):

```python
# List comprehension - creates full list in memory
squares_list = [x**2 for x in range(1000000)]  # Uses lots of memory

# Generator expression - computes on demand
squares_gen = (x**2 for x in range(1000000))  # Minimal memory

# Usage
for square in squares_gen:
    print(square)
    if square > 100:
        break  # Can stop early

# Convert to list if needed
result = list(squares_gen)
```

### When to Use Generators

```python
# Sum of large sequence
total = sum(x**2 for x in range(1000000))  # Efficient!

# Check if any match
has_large = any(x > 100 for x in numbers)

# Check if all match
all_positive = all(x > 0 for x in numbers)

# Get first matching (with next)
first_even = next((x for x in numbers if x % 2 == 0), None)
```

## Practical Examples

### 1. Processing CSV Data

```python
# Parse CSV rows
csv_data = [
    "Alice,30,NYC",
    "Bob,25,LA",
    "Charlie,35,Chicago"
]

users = [
    {"name": parts[0], "age": int(parts[1]), "city": parts[2]}
    for line in csv_data
    for parts in [line.split(",")]
]
```

### 2. Filtering Objects

```python
class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

users = [User("Alice", 30), User("Bob", 17), User("Charlie", 25)]
adult_names = [user.name for user in users if user.age >= 18]
# ['Alice', 'Charlie']
```

### 3. Transforming API Data

```python
# API response
api_data = [
    {"id": 1, "name": "Product A", "price": 19.99},
    {"id": 2, "name": "Product B", "price": 29.99},
    {"id": 3, "name": "Product C", "price": 9.99}
]

# Extract names
names = [item["name"] for item in api_data]

# Create lookup dict
lookup = {item["id"]: item["name"] for item in api_data}

# Calculate total
total = sum(item["price"] for item in api_data)
```

### 4. Matrix Operations

```python
# Transpose matrix
matrix = [[1, 2, 3], [4, 5, 6]]
transposed = [[row[i] for row in matrix] for i in range(3)]
# [[1, 4], [2, 5], [3, 6]]

# Or using zip
transposed = [list(col) for col in zip(*matrix)]
```

## When NOT to Use Comprehensions

```python
# TOO COMPLEX - use regular loop
# Bad
result = [
    process(item) for sublist in data
    for item in sublist
    if validate(item)
    if item.status == "active"
    if item.score > threshold
]

# Good - regular loop for complex logic
result = []
for sublist in data:
    for item in sublist:
        if not validate(item):
            continue
        if item.status != "active":
            continue
        if item.score <= threshold:
            continue
        result.append(process(item))
```

## Best Practices

1. **Keep it simple and readable**
   ```python
   # Good
   evens = [x for x in numbers if x % 2 == 0]

   # Too complex
   result = [f(x) for sublist in nested for x in sublist if p(x) if q(x)]
   ```

2. **Use generator expressions for large datasets**
   ```python
   # Large data - use generator
   total = sum(x**2 for x in range(10000000))
   ```

3. **Name intermediate results for clarity**
   ```python
   # Instead of nested comprehension
   flat = [num for row in matrix for num in row]

   # Consider
   rows = [[1, 2], [3, 4]]
   flat = [num for row in rows for num in row]
   ```

4. **Use comprehensions for transformation, loops for side effects**
   ```python
   # Good - transformation
   squares = [x**2 for x in numbers]

   # Bad - side effects in comprehension
   [print(x) for x in numbers]  # Don't do this!

   # Good - use regular loop
   for x in numbers:
       print(x)
   ```

---

**Previous:** [Module 09: File I/O](../module_09_file_io/README.md)
**Next:** [Module 11: Iterators & Generators](../module_11_iterators_generators/README.md)
