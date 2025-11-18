"""
Module 01: Introduction & Setup - Examples
This file contains runnable examples demonstrating Python basics.
"""

# ============================================================================
# Example 1: The Zen of Python
# ============================================================================
print("=" * 60)
print("Example 1: The Zen of Python")
print("=" * 60)
import this  # This prints Python's design philosophy


# ============================================================================
# Example 2: Dynamic Typing
# ============================================================================
print("\n" + "=" * 60)
print("Example 2: Dynamic Typing")
print("=" * 60)

# Variables don't need type declarations
name = "Alice"
age = 30
height = 5.7
is_developer = True

print(f"name: {name}, type: {type(name)}")
print(f"age: {age}, type: {type(age)}")
print(f"height: {height}, type: {type(height)}")
print(f"is_developer: {is_developer}, type: {type(is_developer)}")

# Variables can change types (not recommended, but possible)
x = 42
print(f"x as int: {x}, type: {type(x)}")
x = "now I'm a string"
print(f"x as string: {x}, type: {type(x)}")


# ============================================================================
# Example 3: String Formatting (vs Java/Kotlin)
# ============================================================================
print("\n" + "=" * 60)
print("Example 3: String Formatting")
print("=" * 60)

name = "Python"
version = 3.11

# Old style (like Java's String.format)
print("Hello, %s! Version: %.2f" % (name, version))

# New style
print("Hello, {}! Version: {}".format(name, version))

# F-strings (modern, preferred - like Kotlin's string templates)
print(f"Hello, {name}! Version: {version}")

# F-strings with expressions
price = 19.99
quantity = 3
print(f"Total: ${price * quantity:.2f}")


# ============================================================================
# Example 4: Everything is an Object
# ============================================================================
print("\n" + "=" * 60)
print("Example 4: Everything is an Object")
print("=" * 60)

# Even primitive types are objects
number = 42
print(f"Type of 42: {type(number)}")
print(f"Number as binary: {number.bit_length()} bits needed")

# Functions are objects
def greet():
    return "Hello!"

print(f"Type of function: {type(greet)}")
print(f"Function name: {greet.__name__}")

# Classes are objects
class MyClass:
    pass

print(f"Type of class: {type(MyClass)}")


# ============================================================================
# Example 5: Duck Typing
# ============================================================================
print("\n" + "=" * 60)
print("Example 5: Duck Typing")
print("=" * 60)

class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class Person:
    def speak(self):
        return "Hello!"

def make_it_speak(thing):
    """
    This function doesn't care about the type,
    only that the object has a speak() method
    """
    return thing.speak()

# All work because they have speak() method
print(make_it_speak(Dog()))
print(make_it_speak(Cat()))
print(make_it_speak(Person()))


# ============================================================================
# Example 6: Multiple Assignment
# ============================================================================
print("\n" + "=" * 60)
print("Example 6: Multiple Assignment (Destructuring)")
print("=" * 60)

# Assign multiple variables at once
x, y, z = 1, 2, 3
print(f"x={x}, y={y}, z={z}")

# Swap variables (no temp variable needed!)
a, b = 10, 20
print(f"Before swap: a={a}, b={b}")
a, b = b, a
print(f"After swap: a={a}, b={b}")

# Unpack a list
numbers = [1, 2, 3, 4, 5]
first, second, *rest = numbers
print(f"first={first}, second={second}, rest={rest}")


# ============================================================================
# Example 7: None vs null
# ============================================================================
print("\n" + "=" * 60)
print("Example 7: None (Python's null)")
print("=" * 60)

# None is Python's null equivalent
value = None
print(f"value: {value}, type: {type(value)}")

# Check for None
if value is None:
    print("value is None")

# Don't use == for None, use 'is'
if value is not None:
    print("value has a value")
else:
    print("value is still None")


# ============================================================================
# Example 8: Boolean Values
# ============================================================================
print("\n" + "=" * 60)
print("Example 8: Boolean Values")
print("=" * 60)

# Note: True and False are capitalized in Python
is_python_awesome = True
is_java_verbose = True

print(f"Python awesome? {is_python_awesome}")
print(f"Java verbose? {is_java_verbose}")

# Truthy and Falsy values
# False, None, 0, "", [], {}, () are all falsy
# Everything else is truthy
values = [True, False, None, 0, 1, "", "hello", [], [1, 2], {}, {"key": "value"}]

for val in values:
    if val:
        print(f"{repr(val):20} is truthy")
    else:
        print(f"{repr(val):20} is falsy")


# ============================================================================
# Example 9: if __name__ == "__main__"
# ============================================================================
print("\n" + "=" * 60)
print("Example 9: Script vs Module")
print("=" * 60)

def reusable_function():
    """This can be imported by other modules"""
    return "I'm a reusable function!"

# This only runs when script is executed directly
if __name__ == "__main__":
    print("This file is being run directly")
    print(reusable_function())
else:
    print("This file is being imported as a module")


# ============================================================================
# Example 10: Division Operators
# ============================================================================
print("\n" + "=" * 60)
print("Example 10: Division Operators")
print("=" * 60)

a, b = 7, 2

print(f"{a} / {b} = {a / b}")    # Regular division (always float)
print(f"{a} // {b} = {a // b}")  # Floor division (integer result)
print(f"{a} % {b} = {a % b}")    # Modulo (remainder)
print(f"{a} ** {b} = {a ** b}")  # Exponentiation


# ============================================================================
# Example 11: Indentation and Code Blocks
# ============================================================================
print("\n" + "=" * 60)
print("Example 11: Indentation")
print("=" * 60)

# Indentation defines code blocks (no braces needed)
def example_function():
    print("Inside function")

    if True:
        print("Inside if block")

        for i in range(3):
            print(f"  Loop iteration {i}")

    print("Back in function")

example_function()


# ============================================================================
# Example 12: Comments and Docstrings
# ============================================================================
print("\n" + "=" * 60)
print("Example 12: Comments and Docstrings")
print("=" * 60)

# Single line comment (like // in Java/Kotlin)

"""
Multi-line comment or docstring
Can span multiple lines
Like /* ... */ in Java/Kotlin
"""

def documented_function(param1, param2):
    """
    This is a docstring - documentation for the function.

    Args:
        param1: First parameter description
        param2: Second parameter description

    Returns:
        A string result
    """
    return f"{param1} and {param2}"

# Access docstring
print(documented_function.__doc__)


# ============================================================================
# Example 13: List vs Array Comparison
# ============================================================================
print("\n" + "=" * 60)
print("Example 13: Lists (vs Java ArrayList/Kotlin MutableList)")
print("=" * 60)

# Python list is like ArrayList (dynamic, can hold any type)
fruits = ["apple", "banana", "cherry"]
print(f"Fruits: {fruits}")

# Add item (like .add() in Java)
fruits.append("orange")
print(f"After append: {fruits}")

# Remove item
fruits.remove("banana")
print(f"After remove: {fruits}")

# Access by index
print(f"First fruit: {fruits[0]}")
print(f"Last fruit: {fruits[-1]}")  # Negative indexing!

# Slicing (no equivalent in Java/Kotlin)
print(f"First two: {fruits[0:2]}")


# ============================================================================
# Example 14: Dictionary vs HashMap
# ============================================================================
print("\n" + "=" * 60)
print("Example 14: Dictionaries (vs Java HashMap/Kotlin Map)")
print("=" * 60)

# Dictionary - like HashMap in Java, Map in Kotlin
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

print(f"Person: {person}")
print(f"Name: {person['name']}")
print(f"Age: {person.get('age')}")  # Safe access (returns None if not found)

# Add new key
person["email"] = "alice@example.com"
print(f"Updated: {person}")

# Iterate
for key, value in person.items():
    print(f"  {key}: {value}")


# ============================================================================
# Summary
# ============================================================================
print("\n" + "=" * 60)
print("Summary")
print("=" * 60)
print("""
Key Takeaways:
1. Python uses dynamic typing - no type declarations needed
2. Indentation is syntactically significant (use 4 spaces)
3. Everything is an object, including functions and classes
4. Duck typing - objects are defined by behavior, not type
5. Rich built-in types: list, dict, set, tuple
6. F-strings for string formatting
7. None instead of null
8. True/False instead of true/false
9. Use 'is' for None checks, '==' for value equality
10. if __name__ == "__main__" for script execution
""")

print("\nNext: Complete exercises.py to practice these concepts!")
