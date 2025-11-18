"""
Module 02: Data Types & Variables - Exercises
Complete the exercises below and run this file to check your solutions.
"""

# Exercise 1: Numeric Operations
def exercise_1(a: int, b: int) -> dict:
    """
    Given two integers, return a dictionary with:
    - 'sum': their sum
    - 'difference': a - b
    - 'product': their product
    - 'quotient': a / b (float division)
    - 'floor_division': a // b
    - 'modulo': a % b
    - 'power': a ** b
    """
    # TODO: Implement this function
    pass


# Exercise 2: String Manipulation
def exercise_2(text: str) -> dict:
    """
    Given a string, return a dictionary with:
    - 'length': length of the string
    - 'uppercase': string in uppercase
    - 'lowercase': string in lowercase
    - 'title': string in title case
    - 'reversed': string reversed
    - 'words': number of words (split by space)
    """
    # TODO: Implement this function
    pass


# Exercise 3: String Slicing
def exercise_3(text: str) -> tuple:
    """
    Given a string, return a tuple with:
    - first character
    - last character
    - first 3 characters
    - last 3 characters
    - every second character
    - reversed string (using slicing)
    """
    # TODO: Implement this function
    pass


# Exercise 4: Type Conversion
def exercise_4(value: str) -> dict:
    """
    Given a string representation of a number,
    return a dictionary with conversions:
    - 'as_int': converted to integer
    - 'as_float': converted to float
    - 'as_bool': converted to boolean
    Hint: bool("0") is True! Think about what makes sense.
    """
    # TODO: Implement this function
    pass


# Exercise 5: F-String Formatting
def exercise_5(name: str, age: int, salary: float) -> str:
    """
    Create a formatted string using f-strings:
    "{name} is {age} years old and earns ${salary} per year."
    The salary should be formatted with 2 decimal places.
    """
    # TODO: Implement this function
    pass


# Exercise 6: Boolean Logic
def exercise_6(x: int) -> dict:
    """
    Given an integer x, return a dictionary with:
    - 'is_positive': True if x > 0
    - 'is_even': True if x is even
    - 'is_in_range': True if 10 <= x <= 20
    - 'is_divisible_by_3_and_5': True if divisible by both 3 and 5
    """
    # TODO: Implement this function
    pass


# Exercise 7: None Handling
def exercise_7(value):
    """
    Return "null" if value is None,
    otherwise return the string representation of the value.
    """
    # TODO: Implement this function
    pass


# Exercise 8: Complex Numbers
def exercise_8(real: float, imag: float) -> dict:
    """
    Create a complex number from real and imaginary parts.
    Return a dictionary with:
    - 'complex': the complex number
    - 'real_part': real part
    - 'imag_part': imaginary part
    - 'magnitude': absolute value (magnitude)
    """
    # TODO: Implement this function
    pass


# Exercise 9: String Methods
def exercise_9(email: str) -> dict:
    """
    Given an email address, extract information:
    - 'username': part before @
    - 'domain': part after @
    - 'is_valid': True if contains @ and domain has a dot
    """
    # TODO: Implement this function
    pass


# Exercise 10: Number Formatting
def exercise_10(number: float) -> dict:
    """
    Given a float, return different string formats:
    - 'two_decimals': formatted to 2 decimal places
    - 'percentage': formatted as percentage (e.g., 0.95 -> "95.00%")
    - 'currency': formatted as USD (e.g., "$1,234.56")
    - 'scientific': in scientific notation
    """
    # TODO: Implement this function
    pass


# =============================================================================
# TESTS - Don't modify below this line
# =============================================================================

def test_exercise_1():
    result = exercise_1(10, 3)
    assert result['sum'] == 13
    assert result['difference'] == 7
    assert result['product'] == 30
    assert result['quotient'] == 10 / 3
    assert result['floor_division'] == 3
    assert result['modulo'] == 1
    assert result['power'] == 1000
    print("✓ Exercise 1 passed!")


def test_exercise_2():
    result = exercise_2("  Hello World  ")
    assert result['length'] == 15
    assert result['uppercase'] == "  HELLO WORLD  "
    assert result['lowercase'] == "  hello world  "
    assert result['title'] == "  Hello World  "
    assert result['reversed'] == "  dlroW olleH  "
    assert result['words'] == 2
    print("✓ Exercise 2 passed!")


def test_exercise_3():
    result = exercise_3("Python")
    assert result == ('P', 'n', 'Pyt', 'hon', 'Pto', 'nohtyP')
    print("✓ Exercise 3 passed!")


def test_exercise_4():
    result = exercise_4("42")
    assert result['as_int'] == 42
    assert result['as_float'] == 42.0
    assert result['as_bool'] == True
    print("✓ Exercise 4 passed!")


def test_exercise_5():
    result = exercise_5("Alice", 30, 75000.5)
    expected = "Alice is 30 years old and earns $75000.50 per year."
    assert result == expected
    print("✓ Exercise 5 passed!")


def test_exercise_6():
    result = exercise_6(15)
    assert result['is_positive'] == True
    assert result['is_even'] == False
    assert result['is_in_range'] == True
    assert result['is_divisible_by_3_and_5'] == True

    result2 = exercise_6(-4)
    assert result2['is_positive'] == False
    assert result2['is_even'] == True
    print("✓ Exercise 6 passed!")


def test_exercise_7():
    assert exercise_7(None) == "null"
    assert exercise_7(42) == "42"
    assert exercise_7("hello") == "hello"
    print("✓ Exercise 7 passed!")


def test_exercise_8():
    result = exercise_8(3, 4)
    assert result['complex'] == 3 + 4j
    assert result['real_part'] == 3.0
    assert result['imag_part'] == 4.0
    assert result['magnitude'] == 5.0
    print("✓ Exercise 8 passed!")


def test_exercise_9():
    result = exercise_9("user@example.com")
    assert result['username'] == "user"
    assert result['domain'] == "example.com"
    assert result['is_valid'] == True

    result2 = exercise_9("invalid.email")
    assert result2['is_valid'] == False
    print("✓ Exercise 9 passed!")


def test_exercise_10():
    result = exercise_10(1234.5678)
    assert result['two_decimals'] == "1234.57"
    assert result['percentage'] == "123456.78%"
    assert result['currency'] == "$1,234.57"
    assert 'e' in result['scientific'].lower()
    print("✓ Exercise 10 passed!")


def run_all_tests():
    """Run all tests"""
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

    print("Running Module 02 Exercises...\n")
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
        print("\n🎉 Perfect! All exercises completed!")
        print("Ready for Module 03: Control Flow")
    else:
        print(f"\n📚 {failed} exercise(s) need work. Check solutions.py for help.")


if __name__ == "__main__":
    run_all_tests()
