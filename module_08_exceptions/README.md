# Module 08: Exception Handling

## Overview
Learn Python's exception handling system and how it differs from Java and Kotlin's try/catch mechanism.

## Learning Objectives
- Understand try/except (vs try/catch)
- Handle multiple exception types
- Use finally and else clauses
- Create custom exceptions
- Follow exception handling best practices

## Basic Exception Handling

**Java:**
```java
try {
    int result = 10 / 0;
} catch (ArithmeticException e) {
    System.out.println("Error: " + e.getMessage());
} finally {
    System.out.println("Cleanup");
}
```

**Kotlin:**
```kotlin
try {
    val result = 10 / 0
} catch (e: ArithmeticException) {
    println("Error: ${e.message}")
} finally {
    println("Cleanup")
}
```

**Python:**
```python
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error: {e}")
finally:
    print("Cleanup")
```

**Key Differences:**
- `except` instead of `catch`
- Exception name after `except`
- `as` to bind exception to variable

## Catching Multiple Exceptions

```python
# Catch specific exception
try:
    value = int("abc")
except ValueError:
    print("Invalid number format")

# Catch multiple exception types
try:
    result = risky_operation()
except (ValueError, TypeError) as e:
    print(f"Error: {e}")

# Multiple except blocks
try:
    data = get_data()
    result = process(data)
except FileNotFoundError:
    print("File not found")
except ValueError:
    print("Invalid data")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## The else Clause (Python-Specific!)

The `else` block runs if NO exception was raised:

```python
try:
    result = int(user_input)
except ValueError:
    print("Invalid input")
else:
    # Runs only if no exception
    print(f"Successfully converted: {result}")
finally:
    # Always runs
    print("Cleanup")

# Example flow:
# user_input = "42"   → else block runs
# user_input = "abc"  → else block skipped
```

**Java/Kotlin don't have this feature!**

## Finally Block

```python
file = None
try:
    file = open("data.txt")
    data = file.read()
except FileNotFoundError:
    print("File not found")
finally:
    # Always executes, even if exception occurred
    if file:
        file.close()

# Better: use context manager (Module 09)
with open("data.txt") as file:
    data = file.read()  # Automatically closes
```

## Common Built-in Exceptions

```python
# ValueError - invalid value
int("abc")  # ValueError: invalid literal

# TypeError - wrong type
"hello" + 5  # TypeError: can only concatenate str

# KeyError - missing dict key
d = {"a": 1}
d["b"]  # KeyError: 'b'

# IndexError - index out of range
lst = [1, 2, 3]
lst[10]  # IndexError: list index out of range

# AttributeError - attribute doesn't exist
obj.nonexistent  # AttributeError

# FileNotFoundError - file doesn't exist
open("missing.txt")  # FileNotFoundError

# ZeroDivisionError - division by zero
10 / 0  # ZeroDivisionError

# ImportError - module not found
import nonexistent_module  # ImportError/ModuleNotFoundError
```

## Exception Hierarchy

```
BaseException
├── SystemExit
├── KeyboardInterrupt
└── Exception
    ├── ArithmeticError
    │   ├── ZeroDivisionError
    │   └── OverflowError
    ├── LookupError
    │   ├── KeyError
    │   └── IndexError
    ├── TypeError
    ├── ValueError
    └── ... (many more)
```

**Best Practice:** Catch `Exception`, not `BaseException`

## Custom Exceptions

```python
# Define custom exception
class ValidationError(Exception):
    """Raised when data validation fails"""
    pass

class InsufficientFundsError(Exception):
    """Raised when account has insufficient funds"""
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Insufficient funds: need ${amount}, have ${balance}")

# Use custom exception
def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount

try:
    new_balance = withdraw(100, 150)
except InsufficientFundsError as e:
    print(e)
    print(f"Balance: ${e.balance}")
```

## Raising Exceptions

```python
# Raise built-in exception
def divide(a, b):
    if b == 0:
        raise ValueError("Divisor cannot be zero")
    return a / b

# Re-raise exception
try:
    risky_operation()
except ValueError:
    log_error()
    raise  # Re-raise same exception

# Raise from another exception
try:
    value = get_value()
except KeyError as e:
    raise ValueError("Invalid configuration") from e
```

## Best Practices

### 1. Be Specific with Exceptions

```python
# Bad - too broad
try:
    result = complex_operation()
except Exception:
    print("Something went wrong")

# Good - specific exceptions
try:
    result = complex_operation()
except FileNotFoundError:
    print("File not found")
except ValueError:
    print("Invalid value")
except Exception as e:
    print(f"Unexpected error: {e}")
    raise  # Re-raise if truly unexpected
```

### 2. Don't Catch Everything

```python
# Bad - silently ignores all errors
try:
    dangerous_operation()
except:
    pass

# Good - handle specific cases
try:
    result = operation()
except ValueError:
    result = default_value
```

### 3. Use else for Success Logic

```python
# Good
try:
    data = load_data()
except FileNotFoundError:
    create_default_data()
else:
    # Only runs if load succeeded
    process_data(data)
```

### 4. Clean Up in finally

```python
# Acquire resource
resource = acquire_resource()
try:
    use_resource(resource)
except Exception:
    handle_error()
finally:
    # Always release
    release_resource(resource)
```

### 5. Provide Context in Custom Exceptions

```python
class APIError(Exception):
    def __init__(self, status_code, message):
        self.status_code = status_code
        super().__init__(f"API Error {status_code}: {message}")
```

## Comparison with Java/Kotlin

| Feature | Java/Kotlin | Python |
|---------|-------------|--------|
| Keyword | `catch` | `except` |
| Bind exception | `catch (Exception e)` | `except Exception as e` |
| Checked exceptions | Yes (Java) / No (Kotlin) | No |
| else clause | No | Yes |
| finally | Yes | Yes |
| Multiple exceptions | Java 7+, Kotlin yes | Yes |

---

**Previous:** [Module 07: Modules & Packages](../module_07_modules/README.md)
**Next:** [Module 09: File I/O](../module_09_file_io/README.md)
