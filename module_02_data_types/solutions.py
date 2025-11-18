"""
Module 02: Data Types & Variables - Solutions
"""

def exercise_1(a: int, b: int) -> dict:
    """Numeric operations"""
    return {
        'sum': a + b,
        'difference': a - b,
        'product': a * b,
        'quotient': a / b,
        'floor_division': a // b,
        'modulo': a % b,
        'power': a ** b
    }


def exercise_2(text: str) -> dict:
    """String manipulation"""
    return {
        'length': len(text),
        'uppercase': text.upper(),
        'lowercase': text.lower(),
        'title': text.title(),
        'reversed': text[::-1],
        'words': len(text.split())
    }


def exercise_3(text: str) -> tuple:
    """String slicing"""
    return (
        text[0],      # First character
        text[-1],     # Last character
        text[:3],     # First 3
        text[-3:],    # Last 3
        text[::2],    # Every second
        text[::-1]    # Reversed
    )


def exercise_4(value: str) -> dict:
    """Type conversion"""
    return {
        'as_int': int(value),
        'as_float': float(value),
        'as_bool': bool(int(value))  # Convert to int first, then bool
    }


def exercise_5(name: str, age: int, salary: float) -> str:
    """F-string formatting"""
    return f"{name} is {age} years old and earns ${salary:.2f} per year."


def exercise_6(x: int) -> dict:
    """Boolean logic"""
    return {
        'is_positive': x > 0,
        'is_even': x % 2 == 0,
        'is_in_range': 10 <= x <= 20,
        'is_divisible_by_3_and_5': x % 3 == 0 and x % 5 == 0
    }


def exercise_7(value):
    """None handling"""
    if value is None:
        return "null"
    return str(value)


def exercise_8(real: float, imag: float) -> dict:
    """Complex numbers"""
    c = complex(real, imag)
    return {
        'complex': c,
        'real_part': c.real,
        'imag_part': c.imag,
        'magnitude': abs(c)
    }


def exercise_9(email: str) -> dict:
    """String parsing"""
    if '@' not in email:
        return {
            'username': '',
            'domain': '',
            'is_valid': False
        }

    parts = email.split('@')
    username = parts[0]
    domain = parts[1]
    is_valid = '@' in email and '.' in domain

    return {
        'username': username,
        'domain': domain,
        'is_valid': is_valid
    }


def exercise_10(number: float) -> dict:
    """Number formatting"""
    return {
        'two_decimals': f"{number:.2f}",
        'percentage': f"{number:.2%}",
        'currency': f"${number:,.2f}",
        'scientific': f"{number:e}"
    }


if __name__ == "__main__":
    print("Module 02 Solutions\n")

    print("Exercise 1:", exercise_1(10, 3))
    print("Exercise 2:", exercise_2("  Hello World  "))
    print("Exercise 3:", exercise_3("Python"))
    print("Exercise 4:", exercise_4("42"))
    print("Exercise 5:", exercise_5("Alice", 30, 75000.5))
    print("Exercise 6:", exercise_6(15))
    print("Exercise 7:", exercise_7(None), exercise_7(42))
    print("Exercise 8:", exercise_8(3, 4))
    print("Exercise 9:", exercise_9("user@example.com"))
    print("Exercise 10:", exercise_10(1234.5678))
