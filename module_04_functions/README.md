# Module 04: Functions & Lambdas

## Overview
Master Python functions, parameters, lambdas, decorators, and functional programming concepts. Learn the differences from Java and Kotlin.

## Learning Objectives
- Define and call functions
- Understand parameter types: positional, keyword, default, *args, **kwargs
- Use lambda expressions
- Work with first-class functions
- Understand closures and decorators
- Apply functional programming concepts

## Basic Function Definition

**Java:**
```java
public int add(int a, int b) {
    return a + b;
}
```

**Kotlin:**
```kotlin
fun add(a: Int, b: Int): Int {
    return a + b
}
```

**Python:**
```python
def add(a, b):
    return a + b

# With type hints (recommended)
def add(a: int, b: int) -> int:
    return a + b
```

**Key Differences:**
- Use `def` keyword
- No access modifiers
- Return type hints are optional
- No explicit return type declaration (without hints)

## Parameters

### Positional Parameters

```python
def greet(name, age):
    return f"{name} is {age} years old"

print(greet("Alice", 30))  # Positional
```

### Keyword Arguments

```python
def create_profile(name, age, city):
    return {"name": name, "age": age, "city": city}

# Call with keyword arguments (any order)
create_profile(age=30, city="NYC", name="Alice")

# Mix positional and keyword
create_profile("Alice", age=30, city="NYC")
```

### Default Parameters

**Java:**
```java
// Java doesn't have default parameters
public void log(String message, String level) {
    // ...
}
public void log(String message) {
    log(message, "INFO");  // Overloading
}
```

**Kotlin:**
```kotlin
fun log(message: String, level: String = "INFO") {
    println("[$level] $message")
}
```

**Python:**
```python
def log(message, level="INFO"):
    print(f"[{level}] {message}")

log("Server started")  # Uses default level="INFO"
log("Error occurred", "ERROR")  # Override default
```

### *args (Variable Positional Arguments)

```python
def sum_all(*numbers):
    """Accept any number of positional arguments"""
    total = 0
    for num in numbers:
        total += num
    return total

print(sum_all(1, 2, 3))  # 6
print(sum_all(1, 2, 3, 4, 5))  # 15

# Similar to Java varargs:
// public int sumAll(int... numbers)
```

### **kwargs (Variable Keyword Arguments)

```python
def create_user(**kwargs):
    """Accept any number of keyword arguments"""
    return kwargs

user = create_user(name="Alice", age=30, city="NYC")
print(user)  # {'name': 'Alice', 'age': 30, 'city': 'NYC'}
```

### Combining All Parameter Types

```python
def complex_function(pos1, pos2, *args, default="value", **kwargs):
    """
    pos1, pos2: Required positional parameters
    *args: Additional positional arguments
    default: Keyword parameter with default
    **kwargs: Additional keyword arguments
    """
    print(f"pos1: {pos1}")
    print(f"pos2: {pos2}")
    print(f"args: {args}")
    print(f"default: {default}")
    print(f"kwargs: {kwargs}")

complex_function(1, 2, 3, 4, default="custom", extra="data")
```

### Keyword-Only Arguments (Python 3+)

```python
# Parameters after * are keyword-only
def create_user(name, age, *, city, country):
    """city and country MUST be passed as keywords"""
    return {"name": name, "age": age, "city": city, "country": country}

# This works:
create_user("Alice", 30, city="NYC", country="USA")

# This fails:
# create_user("Alice", 30, "NYC", "USA")  # TypeError!
```

## Return Values

### Single Return

```python
def add(a, b):
    return a + b
```

### Multiple Returns (Tuple Unpacking)

```python
def get_min_max(numbers):
    return min(numbers), max(numbers)

# Unpack into variables
minimum, maximum = get_min_max([1, 2, 3, 4, 5])
print(f"Min: {minimum}, Max: {maximum}")

# Or get as tuple
result = get_min_max([1, 2, 3, 4, 5])
print(result)  # (1, 5)
```

### No Return (None)

```python
def print_message(msg):
    print(msg)
    # Implicit: return None

result = print_message("Hello")
print(result)  # None
```

## Lambda Expressions

**Java:**
```java
Function<Integer, Integer> square = x -> x * x;
```

**Kotlin:**
```kotlin
val square = { x: Int -> x * x }
```

**Python:**
```python
square = lambda x: x * x
print(square(5))  # 25

# Multiple parameters
add = lambda a, b: a + b
print(add(3, 4))  # 7

# Common use: sorting with key
names = ["Alice", "bob", "Charlie"]
sorted_names = sorted(names, key=lambda x: x.lower())
print(sorted_names)  # ['Alice', 'bob', 'Charlie']
```

**Best Practice:** Use lambdas for simple, single-expression functions. For complex logic, use `def`.

## First-Class Functions

Functions are objects in Python:

```python
def greet(name):
    return f"Hello, {name}!"

# Assign to variable
say_hello = greet
print(say_hello("Alice"))  # Hello, Alice!

# Store in data structures
operations = {
    "add": lambda a, b: a + b,
    "multiply": lambda a, b: a * b,
}
print(operations["add"](3, 4))  # 7

# Pass as arguments
def apply_operation(func, a, b):
    return func(a, b)

result = apply_operation(lambda x, y: x + y, 5, 3)
print(result)  # 8
```

## Higher-Order Functions

Functions that take functions as arguments or return functions:

```python
# map, filter, reduce
numbers = [1, 2, 3, 4, 5]

# map: apply function to all elements
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

# filter: select elements matching condition
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4]

# reduce: combine elements
from functools import reduce
sum_all = reduce(lambda a, b: a + b, numbers)
print(sum_all)  # 15
```

## Closures

```python
def outer(x):
    def inner(y):
        return x + y  # inner can access outer's variables
    return inner

add_5 = outer(5)
print(add_5(10))  # 15
print(add_5(20))  # 25

# Practical example: create counter
def make_counter():
    count = 0
    def increment():
        nonlocal count  # Modify outer variable
        count += 1
        return count
    return increment

counter = make_counter()
print(counter())  # 1
print(counter())  # 2
print(counter())  # 3
```

## Decorators

Decorators modify function behavior (like annotations in Java):

```python
# Simple decorator
def log_call(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Finished {func.__name__}")
        return result
    return wrapper

@log_call
def greet(name):
    return f"Hello, {name}!"

greet("Alice")
# Output:
# Calling greet
# Finished greet

# Equivalent to:
# greet = log_call(greet)
```

### Decorator with Arguments

```python
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def say_hello():
    print("Hello!")

say_hello()
# Output:
# Hello!
# Hello!
# Hello!
```

### Common Use Cases

```python
import time
from functools import wraps

def timer(func):
    @wraps(func)  # Preserves function metadata
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.2f}s")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
    return "Done"

slow_function()  # slow_function took 1.00s
```

## Type Hints for Functions

```python
from typing import List, Dict, Optional, Union, Callable

def process_items(items: List[int]) -> List[int]:
    return [x * 2 for x in items]

def get_user(user_id: int) -> Optional[Dict[str, str]]:
    # Returns dict or None
    return {"id": user_id, "name": "Alice"} if user_id == 1 else None

def combine(a: int, b: int, operation: Callable[[int, int], int]) -> int:
    """Function taking another function as parameter"""
    return operation(a, b)

result = combine(5, 3, lambda x, y: x + y)
```

## Best Practices

1. **Use descriptive function names**
   ```python
   def calculate_total_price(items):  # Good
       pass

   def calc(x):  # Bad
       pass
   ```

2. **Write docstrings**
   ```python
   def divide(a: float, b: float) -> float:
       """
       Divide two numbers.

       Args:
           a: Dividend
           b: Divisor

       Returns:
           Result of division

       Raises:
           ZeroDivisionError: If b is zero
       """
       return a / b
   ```

3. **Keep functions small and focused**
   - One function, one responsibility
   - If function is too long, break it down

4. **Use type hints for clarity**
   ```python
   def greet(name: str) -> str:
       return f"Hello, {name}!"
   ```

5. **Avoid mutable default arguments**
   ```python
   # Bad
   def add_item(item, items=[]):
       items.append(item)
       return items

   # Good
   def add_item(item, items=None):
       if items is None:
           items = []
       items.append(item)
       return items
   ```

---

**Previous:** [Module 03: Control Flow](../module_03_control_flow/README.md)
**Next:** [Module 05: Data Structures](../module_05_data_structures/README.md)
