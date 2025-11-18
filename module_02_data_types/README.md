# Module 02: Data Types & Variables

## Overview
In this module, you'll learn about Python's built-in data types and how they compare to Java and Kotlin types. Python's dynamic typing system offers flexibility, while optional type hints provide safety similar to static typing.

## Learning Objectives
- Understand Python's type system (dynamic vs static)
- Master built-in numeric types (int, float, complex)
- Work with strings and string operations
- Use booleans and None
- Apply type conversion and checking
- Use type hints for better code quality

## Dynamic vs Static Typing

### Java/Kotlin Approach (Static)
```java
// Java - types declared at compile time
String name = "Alice";
int age = 30;
// name = 42;  // Compile error!
```

```kotlin
// Kotlin - type inference but still static
val name = "Alice"  // Type inferred as String
var age = 30        // Type inferred as Int
// age = "thirty"   // Compile error!
```

### Python Approach (Dynamic)
```python
# Python - types determined at runtime
name = "Alice"  # Type inferred as str
age = 30        # Type inferred as int
age = "thirty"  # OK! Variable can change type
```

**Key Difference**: In Python, variables are just labels that point to objects. The object has a type, not the variable itself.

## Numeric Types

### 1. Integers (int)

**Java/Kotlin:**
```java
int small = 42;
long big = 9223372036854775807L;
```

**Python:**
```python
small = 42
big = 9223372036854775807  # No size limit!
huge = 999999999999999999999999999999  # Python handles arbitrarily large integers
```

**Key Feature**: Python integers have unlimited precision (only limited by available memory).

#### Common Operations
```python
# Basic arithmetic
a = 10
b = 3

print(a + b)   # 13 (addition)
print(a - b)   # 7 (subtraction)
print(a * b)   # 30 (multiplication)
print(a / b)   # 3.333... (float division - always returns float)
print(a // b)  # 3 (floor division - returns int)
print(a % b)   # 1 (modulo/remainder)
print(a ** b)  # 1000 (exponentiation - 10^3)

# Compound assignment
x = 10
x += 5   # x = 15
x -= 3   # x = 12
x *= 2   # x = 24
x //= 5  # x = 4
```

### 2. Floating-Point Numbers (float)

**Java/Kotlin:**
```java
float f = 3.14f;
double d = 3.14159265359;
```

**Python:**
```python
pi = 3.14159265359  # All floats are double-precision (64-bit)
scientific = 1.5e-4  # Scientific notation: 0.00015
```

#### Precision and Comparison
```python
# Floating-point precision issues (same as Java/Kotlin)
print(0.1 + 0.2)  # 0.30000000000000004 (not exactly 0.3!)

# Use math.isclose() for float comparisons
import math
math.isclose(0.1 + 0.2, 0.3)  # True

# Or use decimal module for precise decimal arithmetic
from decimal import Decimal
d1 = Decimal('0.1')
d2 = Decimal('0.2')
print(d1 + d2)  # Exactly 0.3
```

### 3. Complex Numbers

Python has built-in support for complex numbers (uncommon in Java/Kotlin):

```python
# Complex numbers: a + bj (j is imaginary unit)
z1 = 3 + 4j
z2 = complex(1, 2)  # 1 + 2j

# Operations
print(z1 + z2)       # (4+6j)
print(z1.real)       # 3.0
print(z1.imag)       # 4.0
print(abs(z1))       # 5.0 (magnitude)
```

### Type Conversion

```python
# String to number
x = int("42")        # 42
y = float("3.14")    # 3.14

# Number to string
s = str(42)          # "42"

# Int to float, float to int
f = float(42)        # 42.0
i = int(3.99)        # 3 (truncates, doesn't round!)

# Round before converting
i = int(round(3.99)) # 4

# Handle errors
try:
    x = int("abc")   # Raises ValueError
except ValueError:
    print("Invalid number format")
```

## Strings (str)

Strings in Python are immutable sequences of Unicode characters.

### Creating Strings

```python
# Single or double quotes (no difference)
s1 = 'Hello'
s2 = "World"

# Triple quotes for multi-line strings
multiline = """
This is a
multi-line
string
"""

# Raw strings (escape sequences ignored)
path = r"C:\Users\name\file.txt"  # No need to escape backslashes

# F-strings for formatting (Python 3.6+)
name = "Alice"
age = 30
message = f"My name is {name} and I'm {age} years old"
```

### String Operations

```python
# Concatenation
full_name = "John" + " " + "Doe"  # "John Doe"

# Repetition
laugh = "ha" * 3  # "hahaha"

# Length
len("hello")  # 5

# Indexing (0-based, like Java/Kotlin)
text = "Python"
print(text[0])   # 'P' (first character)
print(text[-1])  # 'n' (last character - negative indexing!)
print(text[-2])  # 'o' (second from last)

# Slicing [start:end:step]
text = "Python Programming"
print(text[0:6])    # "Python" (characters 0-5)
print(text[7:])     # "Programming" (from 7 to end)
print(text[:6])     # "Python" (from start to 5)
print(text[::2])    # "Pto rgamn" (every 2nd character)
print(text[::-1])   # "gnimmargorP nohtyP" (reverse!)
```

### String Methods

```python
text = "  Hello, World!  "

# Case conversion
text.upper()        # "  HELLO, WORLD!  "
text.lower()        # "  hello, world!  "
text.title()        # "  Hello, World!  "
text.capitalize()   # "  hello, world!  "
text.swapcase()     # "  hELLO, wORLD!  "

# Whitespace
text.strip()        # "Hello, World!" (like Java's trim())
text.lstrip()       # "Hello, World!  " (left strip)
text.rstrip()       # "  Hello, World!" (right strip)

# Search and replace
text.replace("World", "Python")  # "  Hello, Python!  "
text.find("World")               # 9 (index of substring, -1 if not found)
text.index("World")              # 9 (like find, but raises ValueError if not found)
"World" in text                  # True (membership test)

# Split and join
words = "a,b,c".split(",")       # ['a', 'b', 'c']
"-".join(words)                  # "a-b-c"

# Check content
"hello".isalpha()                # True (all alphabetic)
"123".isdigit()                  # True (all digits)
"hello123".isalnum()             # True (alphanumeric)
"hello".islower()                # True (all lowercase)

# Padding
"42".zfill(5)                    # "00042" (zero-fill)
"hi".center(10)                  # "    hi    "
"hi".ljust(10)                   # "hi        "
"hi".rjust(10)                   # "        hi"
```

### String Formatting

```python
name = "Alice"
age = 30
pi = 3.14159

# Old style (like printf)
"%s is %d years old" % (name, age)  # "Alice is 30 years old"

# New style
"{} is {} years old".format(name, age)
"{0} is {1} years old".format(name, age)  # Positional
"{name} is {age} years old".format(name=name, age=age)  # Named

# F-strings (modern, preferred)
f"{name} is {age} years old"
f"{name.upper()} is {age} years old"  # Can include expressions
f"Pi: {pi:.2f}"  # "Pi: 3.14" (format specifier)
f"Value: {42:05d}"  # "Value: 00042" (zero-padded)
f"Percent: {0.95:.1%}"  # "Percent: 95.0%"
```

### Comparison with Java/Kotlin

| Operation | Java | Kotlin | Python |
|-----------|------|--------|--------|
| Create | `String s = "hi";` | `val s = "hi"` | `s = "hi"` |
| Length | `s.length()` | `s.length` | `len(s)` |
| Uppercase | `s.toUpperCase()` | `s.uppercase()` | `s.upper()` |
| Substring | `s.substring(0, 2)` | `s.substring(0, 2)` | `s[0:2]` |
| Contains | `s.contains("h")` | `s.contains("h")` | `"h" in s` |
| Split | `s.split(",")` | `s.split(",")` | `s.split(",")` |
| Format | `String.format()` | `"Hi $name"` | `f"Hi {name}"` |

## Booleans (bool)

**Java/Kotlin:**
```java
boolean flag = true;  // lowercase
```

**Python:**
```python
flag = True   # Capitalized!
flag = False  # Capitalized!
```

### Boolean Operations

```python
# Logical operators
True and False   # False  (like && in Java/Kotlin)
True or False    # True   (like || in Java/Kotlin)
not True         # False  (like ! in Java/Kotlin)

# Comparison operators (same as Java/Kotlin)
5 == 5    # True (equality)
5 != 3    # True (inequality)
5 > 3     # True
5 < 3     # False
5 >= 5    # True
5 <= 3    # False

# Chaining comparisons (Python-specific!)
x = 5
1 < x < 10    # True (more readable than (1 < x) && (x < 10))
```

### Truthy and Falsy Values

In Python, any object can be used in a boolean context:

**Falsy values** (evaluate to False):
- `False`
- `None`
- `0`, `0.0`, `0j` (numeric zeros)
- `""`, `''` (empty strings)
- `[]`, `()`, `{}` (empty collections)
- Custom objects with `__bool__` or `__len__` returning False/0

**Everything else is truthy!**

```python
# Using truthiness
if "hello":  # Non-empty string is truthy
    print("This executes")

if []:  # Empty list is falsy
    print("This doesn't execute")

# Check for empty collections
items = []
if not items:  # Pythonic way
    print("List is empty")

# Instead of:
if len(items) == 0:  # Less Pythonic
    print("List is empty")
```

## None Type

**Java:** `null`
**Kotlin:** `null`
**Python:** `None`

```python
# None is Python's null equivalent
value = None

# Check for None (use 'is', not '==')
if value is None:
    print("Value is None")

if value is not None:
    print("Value has a value")

# None is a singleton - there's only one None object
a = None
b = None
a is b  # True (same object)
```

## Type Checking and Conversion

### Checking Types

```python
x = 42

# type() returns the type
print(type(x))        # <class 'int'>
print(type(x).__name__)  # 'int'

# isinstance() checks if object is instance of type
isinstance(x, int)    # True
isinstance(x, (int, float))  # True (can check multiple types)

# Example usage
def process(value):
    if isinstance(value, str):
        return value.upper()
    elif isinstance(value, (int, float)):
        return value * 2
    else:
        raise TypeError("Unsupported type")
```

### Type Conversion

```python
# To int
int("42")       # 42
int(3.7)        # 3 (truncates)
int("0xFF", 16) # 255 (from hex)

# To float
float("3.14")   # 3.14
float(42)       # 42.0

# To string
str(42)         # "42"
str(3.14)       # "3.14"
str([1, 2])     # "[1, 2]"

# To bool
bool(1)         # True
bool(0)         # False
bool("")        # False
bool("hello")   # True
```

## Type Hints (Optional Static Typing)

Python 3.5+ supports optional type hints (like TypeScript for JavaScript):

```python
# Without type hints
def greet(name):
    return f"Hello, {name}!"

# With type hints
def greet(name: str) -> str:
    return f"Hello, {name}!"

# More examples
def add(a: int, b: int) -> int:
    return a + b

def get_user(user_id: int) -> dict:
    return {"id": user_id, "name": "Alice"}

# Optional types
from typing import Optional

def find_user(user_id: int) -> Optional[dict]:
    # Returns dict or None
    return None

# Union types
from typing import Union

def process(value: Union[int, str]) -> str:
    return str(value)

# Type aliases
from typing import List, Dict

UserId = int
UserData = Dict[str, Union[str, int]]

def get_user_data(user_id: UserId) -> UserData:
    return {"id": user_id, "name": "Alice", "age": 30}
```

**Important**: Type hints are NOT enforced at runtime. Use tools like `mypy` to check them statically.

## Quick Reference: Type Comparison

| Python | Java | Kotlin | Description |
|--------|------|--------|-------------|
| `int` | `int`, `long`, `BigInteger` | `Int`, `Long`, `BigInteger` | Integer (unlimited precision) |
| `float` | `double` | `Double` | 64-bit floating point |
| `complex` | N/A | N/A | Complex numbers |
| `str` | `String` | `String` | Immutable string |
| `bool` | `boolean` | `Boolean` | True/False (capitalized) |
| `None` | `null` | `null` | Null value |
| `bytes` | `byte[]` | `ByteArray` | Immutable byte sequence |

## Best Practices

1. **Use descriptive variable names** (snake_case)
   ```python
   user_age = 30  # Good
   ua = 30        # Bad
   ```

2. **Use type hints for function signatures**
   ```python
   def calculate_total(price: float, quantity: int) -> float:
       return price * quantity
   ```

3. **Use f-strings for string formatting**
   ```python
   name = "Alice"
   print(f"Hello, {name}!")  # Good
   print("Hello, " + name + "!")  # Less readable
   ```

4. **Use `is` for None checks**
   ```python
   if value is None:  # Good
       pass
   if value == None:  # Bad
       pass
   ```

5. **Embrace truthiness for cleaner code**
   ```python
   if items:  # Good (checks if list is non-empty)
       pass
   if len(items) > 0:  # Less Pythonic
       pass
   ```

## Common Pitfalls for Java/Kotlin Developers

1. **Forgetting True/False are capitalized**
   ```python
   flag = true  # NameError!
   flag = True  # Correct
   ```

2. **Using == instead of is for None**
   ```python
   if x == None:  # Works but not recommended
       pass
   if x is None:  # Correct
       pass
   ```

3. **Expecting integer division from /**
   ```python
   result = 5 / 2  # 2.5 (not 2!)
   result = 5 // 2  # 2 (integer division)
   ```

4. **Forgetting strings are immutable**
   ```python
   s = "hello"
   s[0] = "H"  # TypeError! Strings are immutable
   s = "H" + s[1:]  # Correct way
   ```

## Next Steps

Practice with the exercises to solidify your understanding of Python's type system!

---

**Previous Module:** [Module 01: Introduction & Setup](../module_01_introduction/README.md)
**Next Module:** [Module 03: Control Flow](../module_03_control_flow/README.md)
