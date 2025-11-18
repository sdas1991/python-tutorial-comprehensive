"""
Module 01: Introduction & Setup - Solutions

This file contains complete solutions to all exercises.
Try to solve them yourself first before looking here!
"""


# ============================================================================
# Exercise 1: Variables and Types
# ============================================================================
def exercise_1():
    """
    Create variables for:
    - your_name (string)
    - your_age (integer)
    - your_height (float in meters)
    - is_learning_python (boolean)

    Then return them as a tuple.
    """
    # SOLUTION:
    your_name = "Your Name"  # Replace with your actual name
    your_age = 25  # Replace with your actual age
    your_height = 1.75  # Replace with your actual height in meters
    is_learning_python = True  # You are learning, right?

    return your_name, your_age, your_height, is_learning_python


# ============================================================================
# Exercise 2: String Formatting
# ============================================================================
def exercise_2(name, age, city):
    """
    Create a formatted string using an f-string:
    "My name is {name}, I am {age} years old, and I live in {city}."
    """
    # SOLUTION:
    return f"My name is {name}, I am {age} years old, and I live in {city}."

    # EXPLANATION:
    # F-strings (formatted string literals) are the modern way to format strings.
    # Prefix the string with 'f' and put variables/expressions in {braces}.
    # This is similar to Kotlin's string templates: "$name" or "${expression}"


# ============================================================================
# Exercise 3: Type Checking
# ============================================================================
def exercise_3(value):
    """
    Return the type of the given value as a string.
    """
    # SOLUTION:
    return type(value).__name__

    # EXPLANATION:
    # type(value) returns the type object (e.g., <class 'int'>)
    # .__name__ gives us just the name as a string (e.g., 'int')
    #
    # Alternative:
    # return value.__class__.__name__


# ============================================================================
# Exercise 4: Variable Swapping
# ============================================================================
def exercise_4(a, b):
    """
    Swap the values of a and b using Python's tuple unpacking.
    Return them as a tuple (b, a).
    """
    # SOLUTION:
    a, b = b, a
    return a, b

    # EXPLANATION:
    # In Java/Kotlin, you'd need a temporary variable:
    #   temp = a
    #   a = b
    #   b = temp
    #
    # Python's tuple unpacking makes this elegant and readable.
    # The right side creates a tuple (b, a), then unpacks to a, b


# ============================================================================
# Exercise 5: None Checking
# ============================================================================
def exercise_5(value):
    """
    Check if value is None.
    Return "Value is None" if it is, otherwise return "Value is not None"
    """
    # SOLUTION:
    if value is None:
        return "Value is None"
    else:
        return "Value is not None"

    # EXPLANATION:
    # Use 'is' operator for None checks, not '=='
    # 'is' checks identity (same object in memory)
    # '==' checks equality (same value)
    #
    # For None, always use 'is' because there's only one None object
    #
    # One-liner alternative:
    # return "Value is None" if value is None else "Value is not None"


# ============================================================================
# Exercise 6: Truthiness
# ============================================================================
def exercise_6(value):
    """
    Return True if the value is truthy, False if it's falsy.
    """
    # SOLUTION:
    return bool(value)

    # EXPLANATION:
    # bool() converts any value to boolean
    # Falsy values: False, None, 0, 0.0, "", [], {}, ()
    # Everything else is truthy
    #
    # Alternative (more explicit):
    # if value:
    #     return True
    # else:
    #     return False


# ============================================================================
# Exercise 7: Duck Typing
# ============================================================================
def exercise_7(obj):
    """
    This function should call the 'describe()' method on the given object
    and return its result.
    """
    # SOLUTION:
    return obj.describe()

    # EXPLANATION:
    # Duck typing: "If it walks like a duck and quacks like a duck..."
    # We don't check the type, we just call the method.
    # If the object doesn't have describe(), it will raise AttributeError.
    #
    # In Java/Kotlin, you'd need an interface:
    #   interface Describable {
    #       String describe();
    #   }
    # And obj would need to implement it.
    #
    # Python is more flexible (but less safe at compile time)


# ============================================================================
# Exercise 8: Multiple Assignment
# ============================================================================
def exercise_8():
    """
    Create three variables in a single line: x=1, y=2, z=3
    Return them as a tuple.
    """
    # SOLUTION:
    x, y, z = 1, 2, 3
    return x, y, z

    # EXPLANATION:
    # Multiple assignment (tuple unpacking) is a Python feature
    # The right side creates a tuple (1, 2, 3)
    # The left side unpacks it to x, y, z
    #
    # This works for any iterable:
    # a, b, c = [1, 2, 3]
    # x, y = "ab"
    # first, *rest = [1, 2, 3, 4, 5]


# ============================================================================
# Exercise 9: Division Operations
# ============================================================================
def exercise_9(a, b):
    """
    Return a dictionary with three division results:
    - 'regular': regular division (/)
    - 'floor': floor division (//)
    - 'modulo': modulo (%)
    """
    # SOLUTION:
    return {
        'regular': a / b,
        'floor': a // b,
        'modulo': a % b
    }

    # EXPLANATION:
    # Python 3 has different division operators:
    # / always returns float (even for integers)
    # // returns floor division (rounds down to integer)
    # % returns remainder (modulo)
    #
    # In Java/Kotlin:
    # int / int = int (truncated)
    # double / double = double
    #
    # Python example:
    # 7 / 2 = 3.5
    # 7 // 2 = 3
    # 7 % 2 = 1


# ============================================================================
# Exercise 10: String Methods
# ============================================================================
def exercise_10(text):
    """
    Return a dictionary with:
    - 'uppercase': text in uppercase
    - 'lowercase': text in lowercase
    - 'title': text in title case
    - 'length': length of text
    """
    # SOLUTION:
    return {
        'uppercase': text.upper(),
        'lowercase': text.lower(),
        'title': text.title(),
        'length': len(text)
    }

    # EXPLANATION:
    # Strings in Python are objects with many built-in methods:
    # .upper() - converts to uppercase
    # .lower() - converts to lowercase
    # .title() - converts to title case (first letter of each word capitalized)
    # len() - built-in function for length
    #
    # Unlike Java's "string".toUpperCase(), Python uses .upper()
    # Python string methods return new strings (strings are immutable)


# ============================================================================
# Additional Examples and Tips
# ============================================================================

def additional_tips():
    """
    Extra examples to help understand Python better
    """

    # 1. String methods (compare to Java)
    text = "  Hello, World!  "
    print(text.strip())  # Like Java's trim()
    print(text.replace("World", "Python"))  # Like Java's replace()
    print(text.split(","))  # Like Java's split()
    print("-".join(["a", "b", "c"]))  # No direct Java equivalent

    # 2. List methods (compare to ArrayList)
    numbers = [1, 2, 3]
    numbers.append(4)  # Like add()
    numbers.insert(0, 0)  # Like add(index, element)
    numbers.remove(2)  # Removes first occurrence
    last = numbers.pop()  # Removes and returns last element

    # 3. Dictionary methods (compare to HashMap)
    data = {"name": "Alice", "age": 30}
    print(data.get("name"))  # Like get(), returns None if not found
    print(data.keys())  # Like keySet()
    print(data.values())  # Like values()
    print(data.items())  # Returns (key, value) pairs

    # 4. Type conversion
    x = int("42")  # String to int
    y = float("3.14")  # String to float
    z = str(42)  # Int to string
    a = list("hello")  # String to list of chars

    # 5. Useful built-in functions
    print(max([1, 2, 3]))  # Maximum
    print(min([1, 2, 3]))  # Minimum
    print(sum([1, 2, 3]))  # Sum
    print(abs(-5))  # Absolute value
    print(round(3.14159, 2))  # Round to 2 decimal places


# ============================================================================
# Run the solutions
# ============================================================================

if __name__ == "__main__":
    print("Module 01 Solutions")
    print("=" * 60)

    print("\nExercise 1:")
    print(exercise_1())

    print("\nExercise 2:")
    print(exercise_2("Alice", 30, "NYC"))

    print("\nExercise 3:")
    print(f"Type of 42: {exercise_3(42)}")
    print(f"Type of 'hello': {exercise_3('hello')}")

    print("\nExercise 4:")
    print(f"Swap (10, 20): {exercise_4(10, 20)}")

    print("\nExercise 5:")
    print(exercise_5(None))
    print(exercise_5("something"))

    print("\nExercise 6:")
    print(f"Truthiness of 0: {exercise_6(0)}")
    print(f"Truthiness of 'hello': {exercise_6('hello')}")

    print("\nExercise 7:")
    class Example:
        def describe(self):
            return "I'm an example"
    print(exercise_7(Example()))

    print("\nExercise 8:")
    print(exercise_8())

    print("\nExercise 9:")
    print(exercise_9(7, 2))

    print("\nExercise 10:")
    print(exercise_10("hello world"))

    print("\n" + "=" * 60)
    print("All solutions demonstrated successfully!")
    print("\nNow try running exercises.py to test your own code!")
