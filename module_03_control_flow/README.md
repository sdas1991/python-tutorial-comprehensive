# Module 03: Control Flow

## Overview
Learn Python's control flow structures: if/elif/else, for loops, while loops, and how they compare to Java and Kotlin.

## Learning Objectives
- Master conditional statements (if/elif/else)
- Use for loops with ranges, sequences, and iterables
- Understand while loops and loop control (break, continue, pass)
- Learn the unique else clause with loops
- Use match/case (Python 3.10+)

## Conditional Statements

### if/elif/else

**Java:**
```java
if (age < 18) {
    System.out.println("Minor");
} else if (age < 65) {
    System.out.println("Adult");
} else {
    System.out.println("Senior");
}
```

**Kotlin:**
```kotlin
if (age < 18) {
    println("Minor")
} else if (age < 65) {
    println("Adult")
} else {
    println("Senior")
}
```

**Python:**
```python
if age < 18:
    print("Minor")
elif age < 65:  # elif, not else if!
    print("Adult")
else:
    print("Senior")
```

**Key Differences:**
- No parentheses needed around conditions
- `elif` instead of `else if`
- Colon (`:`) after conditions
- Indentation defines blocks (no braces)

### Ternary Operator

**Java:**
```java
String result = age >= 18 ? "Adult" : "Minor";
```

**Kotlin:**
```kotlin
val result = if (age >= 18) "Adult" else "Minor"
```

**Python:**
```python
result = "Adult" if age >= 18 else "Minor"
```

### Using Truthiness

```python
# Pythonic - using truthiness
items = []
if not items:
    print("List is empty")

name = ""
if name:
    print(f"Hello, {name}")
else:
    print("Name is empty")

# Less Pythonic (Java-style)
if len(items) == 0:
    print("List is empty")
```

## For Loops

### Iterating Over Sequences

**Java:**
```java
String[] fruits = {"apple", "banana", "cherry"};
for (String fruit : fruits) {
    System.out.println(fruit);
}
```

**Kotlin:**
```kotlin
val fruits = listOf("apple", "banana", "cherry")
for (fruit in fruits) {
    println(fruit)
}
```

**Python:**
```python
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:  # Very similar to Kotlin
    print(fruit)
```

### Range-based Loops

**Java:**
```java
for (int i = 0; i < 5; i++) {
    System.out.println(i);
}
```

**Kotlin:**
```kotlin
for (i in 0 until 5) {
    println(i)
}
```

**Python:**
```python
for i in range(5):  # 0, 1, 2, 3, 4
    print(i)

# With start and end
for i in range(2, 5):  # 2, 3, 4
    print(i)

# With step
for i in range(0, 10, 2):  # 0, 2, 4, 6, 8
    print(i)

# Reverse
for i in range(5, 0, -1):  # 5, 4, 3, 2, 1
    print(i)
```

### Enumerate (with index)

**Java:**
```java
for (int i = 0; i < fruits.length; i++) {
    System.out.println(i + ": " + fruits[i]);
}
```

**Kotlin:**
```kotlin
for ((index, fruit) in fruits.withIndex()) {
    println("$index: $fruit")
}
```

**Python:**
```python
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Start index from 1
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}: {fruit}")
```

### Zip (parallel iteration)

```python
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
cities = ["NYC", "LA", "Chicago"]

# Iterate multiple sequences together
for name, age, city in zip(names, ages, cities):
    print(f"{name}, {age}, {city}")
```

### Dictionary Iteration

```python
person = {"name": "Alice", "age": 30, "city": "NYC"}

# Iterate keys
for key in person:
    print(key)

# Iterate keys explicitly
for key in person.keys():
    print(key)

# Iterate values
for value in person.values():
    print(value)

# Iterate key-value pairs (most common)
for key, value in person.items():
    print(f"{key}: {value}")
```

## While Loops

**Java/Kotlin:**
```java
int count = 0;
while (count < 5) {
    System.out.println(count);
    count++;
}
```

**Python:**
```python
count = 0
while count < 5:
    print(count)
    count += 1  # No ++ operator in Python!
```

### Infinite Loops

```python
# Infinite loop (use Ctrl+C to stop)
while True:
    user_input = input("Enter 'quit' to exit: ")
    if user_input == 'quit':
        break
    print(f"You entered: {user_input}")
```

## Loop Control: break, continue, pass

### break (exit loop)

**Java/Kotlin:**
```java
for (int i = 0; i < 10; i++) {
    if (i == 5) break;
    System.out.println(i);
}
```

**Python:**
```python
for i in range(10):
    if i == 5:
        break
    print(i)
```

### continue (skip to next iteration)

**Java/Kotlin:**
```java
for (int i = 0; i < 10; i++) {
    if (i % 2 == 0) continue;
    System.out.println(i);
}
```

**Python:**
```python
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)  # Only odd numbers
```

### pass (do nothing placeholder)

```python
# pass is unique to Python
for i in range(10):
    if i % 2 == 0:
        pass  # TODO: implement even number logic
    else:
        print(i)

# Common use: empty class/function definition
class MyClass:
    pass  # Will implement later

def my_function():
    pass  # Will implement later
```

## else Clause with Loops (Python-Specific!)

Python loops can have an `else` clause that executes if the loop completes normally (without `break`).

```python
# Search for a value
numbers = [1, 3, 5, 7, 9]
search = 6

for num in numbers:
    if num == search:
        print(f"Found {search}!")
        break
else:
    # Executes only if break was NOT called
    print(f"{search} not found")

# With while loop
count = 0
while count < 5:
    count += 1
else:
    print("Loop completed normally")
```

**This has no equivalent in Java/Kotlin!**

## Match/Case (Python 3.10+)

Similar to switch/when in Java/Kotlin:

**Java:**
```java
switch (day) {
    case 1:
        System.out.println("Monday");
        break;
    case 2:
        System.out.println("Tuesday");
        break;
    default:
        System.out.println("Other");
}
```

**Kotlin:**
```kotlin
when (day) {
    1 -> println("Monday")
    2 -> println("Tuesday")
    else -> println("Other")
}
```

**Python (3.10+):**
```python
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case _:  # Default case
        print("Other")

# Pattern matching (more powerful!)
match point:
    case (0, 0):
        print("Origin")
    case (0, y):
        print(f"Y-axis at {y}")
    case (x, 0):
        print(f"X-axis at {x}")
    case (x, y):
        print(f"Point at ({x}, {y})")
```

## Comparison Chaining

Python allows chaining comparisons (unique feature):

```python
# Python
x = 5
if 1 < x < 10:  # Readable and elegant
    print("x is between 1 and 10")

# Java/Kotlin equivalent
if (x > 1 && x < 10) {
    System.out.println("x is between 1 and 10");
}

# More examples
if 1 <= x <= 10:
    print("x is in range [1, 10]")

if x < y < z:
    print("Ascending order")
```

## Best Practices

1. **Use `in` for membership tests**
   ```python
   if item in collection:  # Pythonic
       pass

   if collection.contains(item):  # Java-style, don't use in Python
       pass
   ```

2. **Prefer `enumerate()` over range(len())**
   ```python
   # Good
   for i, item in enumerate(items):
       print(i, item)

   # Bad
   for i in range(len(items)):
       print(i, items[i])
   ```

3. **Use `zip()` for parallel iteration**
   ```python
   # Good
   for name, score in zip(names, scores):
       print(f"{name}: {score}")

   # Bad
   for i in range(len(names)):
       print(f"{names[i]}: {scores[i]}")
   ```

4. **Embrace truthiness**
   ```python
   # Good
   if items:
       process(items)

   # Less Pythonic
   if len(items) > 0:
       process(items)
   ```

---

**Previous:** [Module 02: Data Types](../module_02_data_types/README.md)
**Next:** [Module 04: Functions](../module_04_functions/README.md)
