# Module 15: Testing in Python

## Overview
Learn to write tests in Python using unittest and pytest frameworks. Testing is essential for professional software development.

## Learning Objectives
- Write unit tests with unittest and pytest
- Use test fixtures and setup/teardown
- Test exceptions and edge cases
- Mock dependencies
- Measure code coverage
- Follow testing best practices

## Why Testing Matters

**Coming from Java/Kotlin:**
- Java: JUnit
- Kotlin: JUnit, Kotest
- Python: unittest (built-in), pytest (popular)

## unittest Framework (Built-in)

Similar to JUnit:

```python
import unittest

def add(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

class TestMathFunctions(unittest.TestCase):
    """Test case for math functions"""

    def test_add_positive_numbers(self):
        """Test adding positive numbers"""
        result = add(2, 3)
        self.assertEqual(result, 5)

    def test_add_negative_numbers(self):
        result = add(-2, -3)
        self.assertEqual(result, -5)

    def test_divide_normal(self):
        result = divide(10, 2)
        self.assertEqual(result, 5.0)

    def test_divide_by_zero(self):
        """Test exception handling"""
        with self.assertRaises(ValueError):
            divide(10, 0)

if __name__ == '__main__':
    unittest.main()
```

### Common Assertions

```python
class TestAssertions(unittest.TestCase):
    def test_equality(self):
        self.assertEqual(1 + 1, 2)
        self.assertNotEqual(1, 2)

    def test_boolean(self):
        self.assertTrue(True)
        self.assertFalse(False)

    def test_none(self):
        self.assertIsNone(None)
        self.assertIsNotNone("value")

    def test_membership(self):
        self.assertIn(1, [1, 2, 3])
        self.assertNotIn(4, [1, 2, 3])

    def test_types(self):
        self.assertIsInstance(1, int)
        self.assertIsInstance("hello", str)

    def test_comparison(self):
        self.assertGreater(5, 3)
        self.assertLess(3, 5)
        self.assertGreaterEqual(5, 5)

    def test_almost_equal(self):
        # For floating point comparison
        self.assertAlmostEqual(0.1 + 0.2, 0.3)

    def test_regex(self):
        self.assertRegex("hello123", r"\w+\d+")
```

### Setup and Teardown

```python
class TestWithSetup(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """Run once before all tests in class"""
        print("Setting up class")
        cls.shared_resource = create_expensive_resource()

    @classmethod
    def tearDownClass(cls):
        """Run once after all tests in class"""
        print("Tearing down class")
        cls.shared_resource.cleanup()

    def setUp(self):
        """Run before each test method"""
        self.temp_data = [1, 2, 3]

    def tearDown(self):
        """Run after each test method"""
        self.temp_data = None

    def test_something(self):
        self.assertEqual(len(self.temp_data), 3)
```

## pytest Framework (Recommended)

More Pythonic and popular than unittest:

### Basic Tests

```python
# test_math.py
def add(a, b):
    return a + b

def test_add_positive():
    assert add(2, 3) == 5

def test_add_negative():
    assert add(-2, -3) == -5

def test_add_zero():
    assert add(5, 0) == 5
```

**Run tests:**
```bash
pytest test_math.py
pytest  # Run all tests in current directory
pytest -v  # Verbose output
pytest -k "test_add"  # Run tests matching pattern
```

### Testing Exceptions

```python
import pytest

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)

def test_divide_by_zero_with_message():
    with pytest.raises(ValueError, match="Cannot divide"):
        divide(10, 0)
```

### Fixtures

Fixtures provide reusable setup code:

```python
import pytest

@pytest.fixture
def sample_list():
    """Fixture providing a sample list"""
    return [1, 2, 3, 4, 5]

@pytest.fixture
def database_connection():
    """Fixture with setup and teardown"""
    # Setup
    conn = connect_to_database()
    yield conn  # Provide to test
    # Teardown
    conn.close()

def test_list_length(sample_list):
    """Fixture automatically injected"""
    assert len(sample_list) == 5

def test_list_sum(sample_list):
    assert sum(sample_list) == 15

def test_database_query(database_connection):
    result = database_connection.execute("SELECT * FROM users")
    assert len(result) > 0
```

### Parametrized Tests

Run same test with different inputs:

```python
import pytest

@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5),
    (0, 0, 0),
    (-1, 1, 0),
    (100, 200, 300),
])
def test_add(a, b, expected):
    assert add(a, b) == expected

@pytest.mark.parametrize("input,expected", [
    ("hello", "HELLO"),
    ("world", "WORLD"),
    ("", ""),
])
def test_uppercase(input, expected):
    assert input.upper() == expected
```

### Markers

Organize and filter tests:

```python
import pytest

@pytest.mark.slow
def test_slow_operation():
    # This test takes a long time
    result = expensive_computation()
    assert result is not None

@pytest.mark.integration
def test_api_integration():
    response = call_external_api()
    assert response.status_code == 200

@pytest.mark.skip(reason="Not implemented yet")
def test_future_feature():
    pass

@pytest.mark.skipif(sys.version_info < (3, 9), reason="Requires Python 3.9+")
def test_new_feature():
    pass
```

**Run specific markers:**
```bash
pytest -m slow  # Run only slow tests
pytest -m "not slow"  # Skip slow tests
pytest -m integration  # Run integration tests
```

## Testing Classes

```python
class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def is_adult(self):
        return self.age >= 18

    def greet(self):
        return f"Hello, I'm {self.name}"

class TestUser:
    def test_user_creation(self):
        user = User("Alice", 30)
        assert user.name == "Alice"
        assert user.age == 30

    def test_is_adult_true(self):
        user = User("Alice", 30)
        assert user.is_adult() is True

    def test_is_adult_false(self):
        user = User("Bob", 16)
        assert user.is_adult() is False

    def test_greet(self):
        user = User("Alice", 30)
        assert user.greet() == "Hello, I'm Alice"
```

## Mocking

Test code in isolation by mocking dependencies:

```python
from unittest.mock import Mock, patch
import requests

def get_user_data(user_id):
    """Fetch user data from API"""
    response = requests.get(f"https://api.example.com/users/{user_id}")
    return response.json()

def test_get_user_data():
    """Mock the requests.get call"""
    with patch('requests.get') as mock_get:
        # Configure mock
        mock_get.return_value.json.return_value = {
            "id": 1,
            "name": "Alice"
        }

        # Call function
        result = get_user_data(1)

        # Verify
        assert result["name"] == "Alice"
        mock_get.assert_called_once_with("https://api.example.com/users/1")
```

### Mock Objects

```python
from unittest.mock import Mock

def test_with_mock():
    # Create mock object
    mock_db = Mock()

    # Configure return values
    mock_db.get_user.return_value = {"name": "Alice"}
    mock_db.count.return_value = 100

    # Use mock
    user = mock_db.get_user(1)
    assert user["name"] == "Alice"

    count = mock_db.count()
    assert count == 100

    # Verify calls
    mock_db.get_user.assert_called_with(1)
    mock_db.count.assert_called_once()
```

### Patching Decorators

```python
@patch('module.external_function')
def test_with_decorator(mock_function):
    mock_function.return_value = "mocked"
    result = my_function_that_calls_external()
    assert result == "mocked"
```

## Code Coverage

Measure how much code is tested:

```bash
# Install coverage
pip install pytest-cov

# Run tests with coverage
pytest --cov=mymodule tests/

# Generate HTML report
pytest --cov=mymodule --cov-report=html tests/

# Fail if coverage below threshold
pytest --cov=mymodule --cov-fail-under=80 tests/
```

## Testing Best Practices

### 1. AAA Pattern (Arrange, Act, Assert)

```python
def test_user_creation():
    # Arrange
    name = "Alice"
    age = 30

    # Act
    user = User(name, age)

    # Assert
    assert user.name == name
    assert user.age == age
```

### 2. One Assertion Per Test (Generally)

```python
# Good
def test_user_name():
    user = User("Alice", 30)
    assert user.name == "Alice"

def test_user_age():
    user = User("Alice", 30)
    assert user.age == 30

# Acceptable for related assertions
def test_user_creation():
    user = User("Alice", 30)
    assert user.name == "Alice"
    assert user.age == 30
```

### 3. Descriptive Test Names

```python
# Good
def test_user_is_adult_when_age_is_18_or_more():
    pass

def test_user_is_not_adult_when_age_is_less_than_18():
    pass

# Bad
def test_user_1():
    pass
```

### 4. Test Edge Cases

```python
def test_divide():
    # Normal case
    assert divide(10, 2) == 5

    # Edge cases
    assert divide(0, 1) == 0  # Zero numerator
    assert divide(1, 1) == 1  # Equal numbers

    # Error cases
    with pytest.raises(ValueError):
        divide(1, 0)  # Zero denominator
```

### 5. Don't Test Implementation Details

```python
# Bad - testing internal implementation
def test_user_internal_cache():
    user = User("Alice", 30)
    assert user._cache is not None

# Good - testing behavior
def test_user_name_retrieval():
    user = User("Alice", 30)
    assert user.get_name() == "Alice"
```

## Test Organization

```
project/
├── src/
│   ├── __init__.py
│   ├── user.py
│   └── utils.py
├── tests/
│   ├── __init__.py
│   ├── test_user.py
│   └── test_utils.py
├── pytest.ini
└── requirements-dev.txt
```

**pytest.ini:**
```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
```

## Comparison with Java/Kotlin

| Feature | JUnit/Kotest | unittest | pytest |
|---------|--------------|----------|--------|
| Assertions | `assertEquals` | `assertEqual` | `assert ==` |
| Setup | `@BeforeEach` | `setUp` | Fixtures |
| Teardown | `@AfterEach` | `tearDown` | Fixtures (yield) |
| Exception | `assertThrows` | `assertRaises` | `pytest.raises` |
| Parametrized | `@ParameterizedTest` | Third-party | `@pytest.mark.parametrize` |
| Mocking | Mockito/MockK | unittest.mock | unittest.mock |

## Quick Reference

```python
# unittest
class TestExample(unittest.TestCase):
    def test_something(self):
        self.assertEqual(1, 1)

# pytest (preferred)
def test_something():
    assert 1 == 1

# With fixture
@pytest.fixture
def data():
    return [1, 2, 3]

def test_with_fixture(data):
    assert len(data) == 3

# Parametrized
@pytest.mark.parametrize("input,expected", [(1, 2), (2, 3)])
def test_increment(input, expected):
    assert input + 1 == expected

# Mock
@patch('module.function')
def test_with_mock(mock_func):
    mock_func.return_value = 42
    assert my_function() == 42
```

---

**Previous:** [Module 14: Concurrency](../module_14_concurrency/README.md)
**Next:** [Module 16: Best Practices](../module_16_best_practices/README.md)
