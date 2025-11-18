# Module 01: Introduction & Setup

## Overview
Welcome to Python! This module introduces you to Python's philosophy, ecosystem, and key differences from Java and Kotlin. You'll set up your development environment and write your first Python programs.

## Learning Objectives
- Understand Python's design philosophy (The Zen of Python)
- Set up Python development environment
- Learn key differences between Python and Java/Kotlin
- Write and run your first Python programs
- Understand Python's execution model

## The Zen of Python

Python has a design philosophy emphasizing code readability and simplicity. Type this in a Python interpreter:

```python
import this
```

Key principles:
- **Simple is better than complex**
- **Readability counts**
- **There should be one obvious way to do it**
- **Explicit is better than implicit**

## Python vs Java/Kotlin: Fundamental Differences

### 1. **Dynamic Typing**

**Java:**
```java
String name = "Alice";
int age = 30;
List<String> items = new ArrayList<>();
```

**Kotlin:**
```kotlin
val name: String = "Alice"
var age: Int = 30
val items: MutableList<String> = mutableListOf()
```

**Python:**
```python
name = "Alice"  # Type inferred as str
age = 30        # Type inferred as int
items = []      # Type inferred as list
```

**Key Takeaway**: Python determines types at runtime. No need for type declarations (though type hints are available).

### 2. **Indentation-Based Syntax**

**Java:**
```java
public class Example {
    public void greet(String name) {
        if (name != null) {
            System.out.println("Hello, " + name);
        }
    }
}
```

**Kotlin:**
```kotlin
class Example {
    fun greet(name: String?) {
        if (name != null) {
            println("Hello, $name")
        }
    }
}
```

**Python:**
```python
class Example:
    def greet(self, name):
        if name is not None:
            print(f"Hello, {name}")
```

**Key Takeaway**: Python uses indentation (4 spaces) instead of braces. Indentation is syntactically significant!

### 3. **No Semicolons**

**Java/Kotlin:**
```java
int x = 10;
int y = 20;
System.out.println(x + y);
```

**Python:**
```python
x = 10
y = 20
print(x + y)
```

**Key Takeaway**: Statements end with newlines, not semicolons.

### 4. **Everything is an Object**

In Python, everything (numbers, functions, classes) is an object:

```python
x = 5
print(type(x))  # <class 'int'>
print(type(print))  # <class 'builtin_function_or_method'>
```

Similar to Kotlin, but more extreme than Java.

### 5. **Multiple Inheritance**

**Java:** Interfaces only (no multiple class inheritance)
**Kotlin:** Interfaces only
**Python:** Full multiple inheritance support

```python
class A:
    def method_a(self):
        return "From A"

class B:
    def method_b(self):
        return "From B"

class C(A, B):  # Multiple inheritance
    pass

c = C()
print(c.method_a())  # Works!
print(c.method_b())  # Works!
```

### 6. **No Access Modifiers**

**Java/Kotlin:**
```java
private String secretKey;
protected int userId;
public String username;
```

**Python:**
```python
_secret_key = "..."  # Convention: "private" (single underscore)
__very_secret = "..."  # Name mangling (double underscore)
username = "..."  # Public
```

**Key Takeaway**: Python relies on conventions, not enforced access control.

### 7. **Duck Typing**

> "If it walks like a duck and quacks like a duck, it's a duck"

Java/Kotlin require explicit interface implementation. Python doesn't:

```python
class Duck:
    def quack(self):
        return "Quack!"

class Person:
    def quack(self):
        return "I'm imitating a duck!"

def make_it_quack(thing):
    # No type requirement - just needs a quack() method
    return thing.quack()

make_it_quack(Duck())    # Works!
make_it_quack(Person())  # Also works!
```

## Setting Up Your Environment

### 1. Install Python

Download Python 3.9+ from [python.org](https://www.python.org/downloads/)

Verify installation:
```bash
python --version
# or
python3 --version
```

### 2. Create a Virtual Environment

Virtual environments isolate project dependencies (like Maven/Gradle for Java):

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Deactivate when done
deactivate
```

### 3. Package Management with pip

**Java:** Maven (pom.xml), Gradle (build.gradle)
**Kotlin:** Gradle (build.gradle.kts)
**Python:** pip (requirements.txt), poetry (pyproject.toml)

```bash
# Install a package
pip install requests

# Install from requirements file
pip install -r requirements.txt

# List installed packages
pip list

# Freeze current packages
pip freeze > requirements.txt
```

### 4. Python REPL (Interactive Shell)

One of Python's best features for learning:

```bash
python
>>> 2 + 2
4
>>> name = "Python"
>>> f"Hello, {name}!"
'Hello, Python!'
>>> exit()
```

### 5. IDEs and Editors

- **PyCharm** (JetBrains - familiar if you use IntelliJ/Android Studio)
- **VS Code** with Python extension
- **Jupyter Notebooks** (great for learning and data science)

## Your First Python Program

### Hello World Comparison

**Java:**
```java
public class HelloWorld {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}
```

**Kotlin:**
```kotlin
fun main() {
    println("Hello, World!")
}
```

**Python:**
```python
print("Hello, World!")
```

**Key Takeaway**: Python is incredibly concise. No class wrapper needed for simple scripts!

### Running Python Code

Three ways to run Python:

1. **Script file:**
   ```bash
   python hello.py
   ```

2. **Interactive REPL:**
   ```bash
   python
   >>> print("Hello")
   ```

3. **Inline with -c:**
   ```bash
   python -c "print('Hello')"
   ```

## Python Execution Model

### Interpreted vs Compiled

**Java/Kotlin:**
- Source code → Bytecode (.class/.dex) → JVM/ART
- Compilation step required

**Python:**
- Source code (.py) → Bytecode (.pyc) → Python interpreter
- Bytecode generation automatic and cached
- No explicit compilation step needed

### The __pycache__ Directory

When you import modules, Python creates `.pyc` files (compiled bytecode) in `__pycache__/`. This is like `.class` files in Java but automatically managed.

## Python File Structure

Unlike Java (one public class per file), Python is flexible:

**my_module.py:**
```python
# Multiple classes in one file
class Person:
    pass

class Employee:
    pass

# Module-level functions
def helper_function():
    pass

# Module-level variables
CONSTANT = 42

# Script execution
if __name__ == "__main__":
    # This runs only when file is executed directly
    print("Running as script")
```

The `if __name__ == "__main__":` block is like `main()` in Java/Kotlin - it runs when the file is executed directly.

## Common Python Gotchas for Java/Kotlin Devs

### 1. Indentation Matters

```python
# Wrong - IndentationError
def greet():
print("Hello")

# Correct
def greet():
    print("Hello")
```

### 2. Case Sensitivity

```python
Name = "Alice"
name = "Bob"
# These are DIFFERENT variables!
```

### 3. Mutable Default Arguments

```python
# Dangerous!
def add_item(item, items=[]):
    items.append(item)
    return items

# Both calls share the same list!
print(add_item(1))  # [1]
print(add_item(2))  # [1, 2]  # Surprise!

# Correct way:
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

### 4. Integer Division

```python
# Python 3
print(5 / 2)   # 2.5 (float division)
print(5 // 2)  # 2 (integer division)

# Java/Kotlin
# 5 / 2 = 2 (integer division)
# 5.0 / 2 = 2.5 (float division)
```

## Naming Conventions (PEP 8)

| Item | Convention | Example |
|------|------------|---------|
| Variables | snake_case | `user_name` |
| Functions | snake_case | `calculate_total()` |
| Classes | PascalCase | `UserProfile` |
| Constants | UPPER_SNAKE_CASE | `MAX_SIZE` |
| Modules | snake_case | `data_processor.py` |

**Java/Kotlin use camelCase for variables/methods; Python uses snake_case.**

## Quick Reference: Syntax Comparison

| Feature | Java | Kotlin | Python |
|---------|------|--------|--------|
| Variable | `int x = 10;` | `var x = 10` | `x = 10` |
| Constant | `final int X = 10;` | `val x = 10` | `X = 10` (convention) |
| String interpolation | `String.format()` | `"Hello $name"` | `f"Hello {name}"` |
| Null | `null` | `null` | `None` |
| Boolean | `true/false` | `true/false` | `True/False` |
| Comments | `// comment` | `// comment` | `# comment` |
| Multi-line comment | `/* ... */` | `/* ... */` | `"""..."""` or `'''...'''` |

## Next Steps

Now that you understand Python's philosophy and setup:

1. Complete the exercises in `exercises.py`
2. Experiment with the examples in `examples.py`
3. Try writing simple programs in the REPL
4. Move on to Module 02: Data Types & Variables

## Practice Exercise

Create a file called `hello_name.py` that:
1. Asks for your name using `input()`
2. Prints a greeting
3. Try running it both as a script and importing it as a module

```python
# Hint:
name = input("Enter your name: ")
print(f"Hello, {name}!")
```

---

**Next Module:** [Module 02: Data Types & Variables](../module_02_data_types/README.md)
