"""
Module 02: Data Types & Variables - Examples
Runnable examples demonstrating Python's data types.
"""

print("=" * 70)
print("PYTHON DATA TYPES - Examples for Java/Kotlin Developers")
print("=" * 70)

# ============================================================================
# 1. Integer Types - Unlimited Precision
# ============================================================================
print("\n1. INTEGERS (Unlimited Precision)")
print("-" * 70)

small_int = 42
big_int = 9223372036854775807  # Max long in Java
huge_int = 999999999999999999999999999999  # No limit in Python!

print(f"Small: {small_int}")
print(f"Big: {big_int}")
print(f"Huge: {huge_int}")
print(f"Type: {type(huge_int)}")

# Arithmetic operations
a, b = 17, 5
print(f"\n{a} / {b} = {a / b}")   # 3.4 (float division)
print(f"{a} // {b} = {a // b}")  # 3 (floor division)
print(f"{a} % {b} = {a % b}")    # 2 (modulo)
print(f"{a} ** {b} = {a ** b}")  # 1419857 (exponentiation)

# ============================================================================
# 2. Float Types
# ============================================================================
print("\n2. FLOATING POINT NUMBERS")
print("-" * 70)

pi = 3.14159
scientific = 1.5e-4  # 0.00015

print(f"Pi: {pi}")
print(f"Scientific notation: {scientific}")
print(f"Formatted: {pi:.2f}")  # 2 decimal places

# Precision issues (same as Java/Kotlin)
result = 0.1 + 0.2
print(f"\n0.1 + 0.2 = {result}")  # 0.30000000000000004

import math
print(f"Are they close? {math.isclose(result, 0.3)}")  # True

# Using Decimal for precise arithmetic
from decimal import Decimal
d1 = Decimal('0.1')
d2 = Decimal('0.2')
print(f"Decimal: {d1 + d2}")  # Exactly 0.3

# ============================================================================
# 3. Complex Numbers
# ============================================================================
print("\n3. COMPLEX NUMBERS (Built-in!)")
print("-" * 70)

z1 = 3 + 4j
z2 = complex(1, 2)

print(f"z1 = {z1}")
print(f"z2 = {z2}")
print(f"z1 + z2 = {z1 + z2}")
print(f"Real part of z1: {z1.real}")
print(f"Imaginary part of z1: {z1.imag}")
print(f"Magnitude of z1: {abs(z1)}")

# ============================================================================
# 4. Strings - Comprehensive Operations
# ============================================================================
print("\n4. STRINGS")
print("-" * 70)

# Creation
s1 = 'Single quotes'
s2 = "Double quotes"
s3 = """Multi-line
string"""
s4 = r"Raw string: C:\Users\name"  # No escape processing

print(f"s1: {s1}")
print(f"s2: {s2}")
print(f"s3: {repr(s3)}")
print(f"s4: {s4}")

# Indexing and slicing
text = "Python Programming"
print(f"\nOriginal: {text}")
print(f"First char: {text[0]}")
print(f"Last char: {text[-1]}")  # Negative indexing
print(f"Slice [0:6]: {text[0:6]}")  # "Python"
print(f"Slice [7:]: {text[7:]}")  # "Programming"
print(f"Every 2nd char: {text[::2]}")
print(f"Reversed: {text[::-1]}")

# String methods
sample = "  Hello, World!  "
print(f"\nOriginal: '{sample}'")
print(f"Upper: '{sample.upper()}'")
print(f"Lower: '{sample.lower()}'")
print(f"Stripped: '{sample.strip()}'")
print(f"Replace: '{sample.replace('World', 'Python')}'")

# Split and join
words = "apple,banana,cherry".split(",")
print(f"\nSplit: {words}")
print(f"Join: {'-'.join(words)}")

# String formatting (all methods)
name = "Alice"
age = 30

print("\nString Formatting Methods:")
print("Old style: %s is %d years old" % (name, age))
print("New style: {} is {} years old".format(name, age))
print(f"F-string: {name} is {age} years old")  # Preferred!

# F-string expressions
price = 19.99
quantity = 3
print(f"Total: ${price * quantity:.2f}")

# ============================================================================
# 5. Booleans
# ============================================================================
print("\n5. BOOLEANS")
print("-" * 70)

is_python_awesome = True  # Capitalized!
is_learning = True

print(f"Python awesome? {is_python_awesome}")
print(f"Learning? {is_learning}")

# Logical operations
print(f"\nTrue and False = {True and False}")
print(f"True or False = {True or False}")
print(f"not True = {not True}")

# Comparison chaining (Python-specific!)
x = 5
print(f"\n1 < {x} < 10 = {1 < x < 10}")  # More readable!

# ============================================================================
# 6. Truthiness
# ============================================================================
print("\n6. TRUTHY AND FALSY VALUES")
print("-" * 70)

values = [
    True, False, None,
    0, 1, -1,
    "", "hello",
    [], [1, 2], {},
    {"key": "value"}
]

for val in values:
    if val:
        print(f"{repr(val):20} is TRUTHY")
    else:
        print(f"{repr(val):20} is FALSY")

# ============================================================================
# 7. None Type
# ============================================================================
print("\n7. NONE (Python's null)")
print("-" * 70)

value = None
print(f"value = {value}")
print(f"Type: {type(value)}")

# Checking for None (use 'is', not '==')
if value is None:
    print("Value is None (correct way)")

if value == None:  # Works but not recommended
    print("Value is None (not recommended)")

# None is a singleton
a = None
b = None
print(f"\nNone is singleton: {a is b}")  # True

# ============================================================================
# 8. Type Checking
# ============================================================================
print("\n8. TYPE CHECKING")
print("-" * 70)

x = 42
y = "hello"
z = 3.14

print(f"type({x}) = {type(x)}")
print(f"type({y}) = {type(y)}")
print(f"type({z}) = {type(z)}")

print(f"\nisinstance({x}, int) = {isinstance(x, int)}")
print(f"isinstance({x}, (int, float)) = {isinstance(x, (int, float))}")
print(f"isinstance({y}, str) = {isinstance(y, str)}")

# ============================================================================
# 9. Type Conversion
# ============================================================================
print("\n9. TYPE CONVERSION")
print("-" * 70)

# String to number
s = "42"
print(f"int('{s}') = {int(s)}")
print(f"float('{s}') = {float(s)}")

# Number to string
n = 42
print(f"str({n}) = {repr(str(n))}")

# Int to float and vice versa
print(f"float(42) = {float(42)}")
print(f"int(3.99) = {int(3.99)}")  # Truncates, doesn't round!
print(f"int(round(3.99)) = {int(round(3.99))}")  # Round first

# Bool conversions
print(f"\nbool(1) = {bool(1)}")
print(f"bool(0) = {bool(0)}")
print(f"bool('') = {bool('')}")
print(f"bool('hello') = {bool('hello')}")

# ============================================================================
# 10. Type Hints (Modern Python)
# ============================================================================
print("\n10. TYPE HINTS (Optional Static Typing)")
print("-" * 70)

from typing import Optional, Union, List, Dict

def greet(name: str) -> str:
    """Function with type hints"""
    return f"Hello, {name}!"

def add(a: int, b: int) -> int:
    """Add two integers"""
    return a + b

def find_user(user_id: int) -> Optional[dict]:
    """Returns user dict or None"""
    return {"id": user_id, "name": "Alice"} if user_id == 1 else None

def process(value: Union[int, str]) -> str:
    """Accepts int or str"""
    return str(value)

print(f"greet('Alice') = {greet('Alice')}")
print(f"add(5, 3) = {add(5, 3)}")
print(f"find_user(1) = {find_user(1)}")
print(f"process(42) = {process(42)}")

print("\nNote: Type hints are not enforced at runtime!")
print("Use 'mypy' tool for static type checking.")

# ============================================================================
# 11. Numeric Operations Comparison
# ============================================================================
print("\n11. PYTHON VS JAVA/KOTLIN NUMERIC OPERATIONS")
print("-" * 70)

print("Operation       | Python Result")
print("-" * 40)
print(f"5 / 2           | {5 / 2}  (float division)")
print(f"5 // 2          | {5 // 2}  (floor division)")
print(f"5 % 2           | {5 % 2}  (modulo)")
print(f"5 ** 2          | {5 ** 2}  (exponentiation)")
print(f"2 ** 10         | {2 ** 10}  (2^10)")

print("\nIn Java/Kotlin:")
print("5 / 2 = 2 (int division)")
print("5.0 / 2 = 2.5 (float division)")

# ============================================================================
# 12. String vs StringBuilder
# ============================================================================
print("\n12. STRING IMMUTABILITY")
print("-" * 70)

# Strings are immutable (like Java String, not StringBuilder)
s = "hello"
original_id = id(s)  # Object ID

s = s.upper()  # Creates NEW string
new_id = id(s)

print(f"Original ID: {original_id}")
print(f"New ID: {new_id}")
print(f"Same object? {original_id == new_id}")  # False

# For many concatenations, use join() instead of +
words = ["Python", "is", "awesome"]
result = " ".join(words)  # Efficient
print(f"\nJoined: {result}")

# ============================================================================
# 13. Practical Examples
# ============================================================================
print("\n13. PRACTICAL EXAMPLES")
print("-" * 70)

# Temperature conversion
def celsius_to_fahrenheit(celsius: float) -> float:
    return (celsius * 9/5) + 32

temp_c = 25
temp_f = celsius_to_fahrenheit(temp_c)
print(f"{temp_c}°C = {temp_f:.1f}°F")

# Validate email (simple check)
def is_valid_email(email: str) -> bool:
    return "@" in email and "." in email.split("@")[1]

emails = ["user@example.com", "invalid.email", "test@test.co.uk"]
for email in emails:
    print(f"{email:25} - Valid: {is_valid_email(email)}")

# Format currency
def format_currency(amount: float) -> str:
    return f"${amount:,.2f}"

print(f"\n{format_currency(1234567.89)}")

# ============================================================================
# Summary
# ============================================================================
print("\n" + "=" * 70)
print("SUMMARY - Key Takeaways")
print("=" * 70)
print("""
1. Python integers have unlimited precision
2. / always returns float; use // for integer division
3. Strings are immutable and support rich operations
4. Use f-strings for formatting (modern and readable)
5. True/False are capitalized (not true/false)
6. Use 'is' for None checks, not '=='
7. Embrace truthiness: empty collections are falsy
8. Type hints are optional but recommended
9. Complex numbers are built-in
10. Negative indexing: -1 is last element
""")
