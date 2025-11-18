"""
Module 01: Introduction & Setup - Exercises

Complete the exercises below. Run this file to check your solutions.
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
    # TODO: Create the variables below
    your_name = None
    your_age = None
    your_height = None
    is_learning_python = None

    return your_name, your_age, your_height, is_learning_python


# ============================================================================
# Exercise 2: String Formatting
# ============================================================================
def exercise_2(name, age, city):
    """
    Create a formatted string using an f-string:
    "My name is {name}, I am {age} years old, and I live in {city}."

    Args:
        name: Person's name
        age: Person's age
        city: Person's city

    Returns:
        Formatted string
    """
    # TODO: Create and return the formatted string using an f-string
    pass


# ============================================================================
# Exercise 3: Type Checking
# ============================================================================
def exercise_3(value):
    """
    Return the type of the given value as a string.
    E.g., for 42, return "int"
         for "hello", return "str"
         for 3.14, return "float"
         for True, return "bool"

    Hint: Use type() and .__name__

    Args:
        value: Any value

    Returns:
        String name of the type
    """
    # TODO: Return the type name as a string
    pass


# ============================================================================
# Exercise 4: Variable Swapping
# ============================================================================
def exercise_4(a, b):
    """
    Swap the values of a and b using Python's tuple unpacking.
    Return them as a tuple (b, a).

    Args:
        a: First value
        b: Second value

    Returns:
        Tuple with swapped values
    """
    # TODO: Swap a and b using tuple unpacking and return
    pass


# ============================================================================
# Exercise 5: None Checking
# ============================================================================
def exercise_5(value):
    """
    Check if value is None.
    Return "Value is None" if it is, otherwise return "Value is not None"

    Remember: Use 'is' operator for None checks, not '=='

    Args:
        value: Any value

    Returns:
        Appropriate message string
    """
    # TODO: Check if value is None and return appropriate message
    pass


# ============================================================================
# Exercise 6: Truthiness
# ============================================================================
def exercise_6(value):
    """
    Return True if the value is truthy, False if it's falsy.

    Remember: False, None, 0, "", [], {}, () are falsy

    Args:
        value: Any value

    Returns:
        Boolean indicating truthiness
    """
    # TODO: Return whether value is truthy or falsy
    pass


# ============================================================================
# Exercise 7: Duck Typing
# ============================================================================
def exercise_7(obj):
    """
    This function should call the 'describe()' method on the given object
    and return its result.

    This demonstrates duck typing - we don't care about the object's type,
    only that it has a describe() method.

    Args:
        obj: Any object with a describe() method

    Returns:
        Result of calling obj.describe()
    """
    # TODO: Call describe() on obj and return the result
    pass


# ============================================================================
# Exercise 8: Multiple Assignment
# ============================================================================
def exercise_8():
    """
    Create three variables in a single line: x=1, y=2, z=3
    Return them as a tuple.

    Returns:
        Tuple (x, y, z)
    """
    # TODO: Create x, y, z in one line and return as tuple
    pass


# ============================================================================
# Exercise 9: Division Operations
# ============================================================================
def exercise_9(a, b):
    """
    Return a dictionary with three division results:
    - 'regular': regular division (/)
    - 'floor': floor division (//)
    - 'modulo': modulo (%)

    Args:
        a: Dividend
        b: Divisor

    Returns:
        Dictionary with division results
    """
    # TODO: Create and return dictionary with division results
    pass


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

    Args:
        text: Input string

    Returns:
        Dictionary with transformed strings and length
    """
    # TODO: Create and return dictionary with string transformations
    pass


# ============================================================================
# TESTS - Don't modify below this line
# ============================================================================

def test_exercise_1():
    result = exercise_1()
    assert len(result) == 4, "Should return 4 values"
    assert isinstance(result[0], str), "Name should be a string"
    assert isinstance(result[1], int), "Age should be an integer"
    assert isinstance(result[2], float), "Height should be a float"
    assert isinstance(result[3], bool), "is_learning_python should be a boolean"
    print("✓ Exercise 1 passed!")


def test_exercise_2():
    result = exercise_2("Alice", 30, "NYC")
    expected = "My name is Alice, I am 30 years old, and I live in NYC."
    assert result == expected, f"Expected: {expected}, Got: {result}"
    print("✓ Exercise 2 passed!")


def test_exercise_3():
    assert exercise_3(42) == "int", "Should return 'int' for 42"
    assert exercise_3("hello") == "str", "Should return 'str' for 'hello'"
    assert exercise_3(3.14) == "float", "Should return 'float' for 3.14"
    assert exercise_3(True) == "bool", "Should return 'bool' for True"
    print("✓ Exercise 3 passed!")


def test_exercise_4():
    result = exercise_4(10, 20)
    assert result == (20, 10), f"Expected (20, 10), got {result}"
    print("✓ Exercise 4 passed!")


def test_exercise_5():
    assert exercise_5(None) == "Value is None"
    assert exercise_5(0) == "Value is not None"
    assert exercise_5("") == "Value is not None"
    print("✓ Exercise 5 passed!")


def test_exercise_6():
    assert exercise_6(1) == True, "1 is truthy"
    assert exercise_6(0) == False, "0 is falsy"
    assert exercise_6("") == False, "Empty string is falsy"
    assert exercise_6("hello") == True, "Non-empty string is truthy"
    assert exercise_6([]) == False, "Empty list is falsy"
    assert exercise_6([1]) == True, "Non-empty list is truthy"
    assert exercise_6(None) == False, "None is falsy"
    print("✓ Exercise 6 passed!")


def test_exercise_7():
    class Dog:
        def describe(self):
            return "I'm a dog"

    class Car:
        def describe(self):
            return "I'm a car"

    assert exercise_7(Dog()) == "I'm a dog"
    assert exercise_7(Car()) == "I'm a car"
    print("✓ Exercise 7 passed!")


def test_exercise_8():
    result = exercise_8()
    assert result == (1, 2, 3), f"Expected (1, 2, 3), got {result}"
    print("✓ Exercise 8 passed!")


def test_exercise_9():
    result = exercise_9(7, 2)
    assert result['regular'] == 3.5, f"7 / 2 should be 3.5"
    assert result['floor'] == 3, f"7 // 2 should be 3"
    assert result['modulo'] == 1, f"7 % 2 should be 1"
    print("✓ Exercise 9 passed!")


def test_exercise_10():
    result = exercise_10("hello world")
    assert result['uppercase'] == "HELLO WORLD"
    assert result['lowercase'] == "hello world"
    assert result['title'] == "Hello World"
    assert result['length'] == 11
    print("✓ Exercise 10 passed!")


def run_all_tests():
    """Run all exercise tests"""
    tests = [
        test_exercise_1,
        test_exercise_2,
        test_exercise_3,
        test_exercise_4,
        test_exercise_5,
        test_exercise_6,
        test_exercise_7,
        test_exercise_8,
        test_exercise_9,
        test_exercise_10,
    ]

    print("Running Module 01 Exercises...\n")
    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"✗ {test.__name__} failed: {e}")
            failed += 1
        except Exception as e:
            print(f"✗ {test.__name__} error: {e}")
            failed += 1

    print(f"\n{'='*60}")
    print(f"Results: {passed} passed, {failed} failed out of {len(tests)} tests")
    print(f"{'='*60}")

    if passed == len(tests):
        print("\n🎉 Congratulations! All exercises completed successfully!")
        print("You're ready for Module 02: Data Types & Variables")
    else:
        print(f"\n📚 Keep working! {failed} exercise(s) need attention.")
        print("Check solutions.py if you need help.")


if __name__ == "__main__":
    run_all_tests()
