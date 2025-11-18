# Module 06: Object-Oriented Programming

## Overview
Learn Python's OOP features and how they compare to Java and Kotlin. Python's approach to OOP is flexible and dynamic.

## Learning Objectives
- Define classes and create objects
- Understand __init__ (constructor)
- Work with instance and class attributes
- Implement inheritance (including multiple inheritance)
- Use properties and encapsulation
- Understand special methods (__str__, __repr__, etc.)

## Basic Class Definition

**Java:**
```java
public class Person {
    private String name;
    private int age;

    public Person(String name, int age) {
        this.name = name;
        this.age = age;
    }

    public void greet() {
        System.out.println("Hello, I'm " + name);
    }
}
```

**Kotlin:**
```kotlin
class Person(val name: String, var age: Int) {
    fun greet() {
        println("Hello, I'm $name")
    }
}
```

**Python:**
```python
class Person:
    def __init__(self, name, age):
        """Constructor - called when creating instance"""
        self.name = name
        self.age = age

    def greet(self):
        """Instance method"""
        print(f"Hello, I'm {self.name}")

# Create instance
person = Person("Alice", 30)
person.greet()  # Hello, I'm Alice
```

**Key Differences:**
- No access modifiers (public, private, protected)
- `self` is explicit (like `this` but must be first parameter)
- `__init__` is the constructor
- No type declarations (unless using type hints)

## The __init__ Method (Constructor)

```python
class User:
    def __init__(self, username, email):
        """
        Constructor - called when object is created
        self: reference to the instance being created
        """
        self.username = username
        self.email = email
        self.is_active = True  # Default value

# Create instances
user1 = User("alice", "alice@example.com")
user2 = User("bob", "bob@example.com")
```

### Constructor with Default Parameters

```python
class Product:
    def __init__(self, name, price, quantity=0):
        self.name = name
        self.price = price
        self.quantity = quantity

p1 = Product("Book", 19.99)
p2 = Product("Pen", 1.99, 100)
```

### Type Hints for Better Documentation

```python
class Person:
    def __init__(self, name: str, age: int):
        self.name: str = name
        self.age: int = age

    def greet(self) -> None:
        print(f"Hello, I'm {self.name}")
```

## Instance vs Class Attributes

```python
class Dog:
    # Class attribute (shared by all instances)
    species = "Canis familiaris"

    def __init__(self, name, age):
        # Instance attributes (unique to each instance)
        self.name = name
        self.age = age

dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

print(dog1.species)  # "Canis familiaris" (from class)
print(dog2.species)  # "Canis familiaris" (from class)

Dog.species = "Canis lupus"  # Modify class attribute
print(dog1.species)  # "Canis lupus" (changed for all)
```

## Instance Methods, Class Methods, Static Methods

```python
class MathUtils:
    pi = 3.14159

    def __init__(self, value):
        self.value = value

    # Instance method - operates on instance
    def square(self):
        return self.value ** 2

    # Class method - operates on class
    @classmethod
    def from_string(cls, value_str):
        """Alternative constructor"""
        return cls(float(value_str))

    # Static method - utility function
    @staticmethod
    def add(a, b):
        """Doesn't need instance or class"""
        return a + b

# Instance method
m = MathUtils(5)
print(m.square())  # 25

# Class method (alternative constructor)
m2 = MathUtils.from_string("10")
print(m2.value)  # 10.0

# Static method
print(MathUtils.add(3, 4))  # 7
```

**Comparison:**

| Python | Java | Kotlin |
|--------|------|--------|
| Instance method | Instance method | Member function |
| `@classmethod` | Static method (often) | Companion object |
| `@staticmethod` | Static method | Top-level/companion function |

## Inheritance

### Single Inheritance

**Java:**
```java
public class Employee extends Person {
    private double salary;

    public Employee(String name, int age, double salary) {
        super(name, age);
        this.salary = salary;
    }
}
```

**Kotlin:**
```kotlin
class Employee(name: String, age: Int, val salary: Double)
    : Person(name, age)
```

**Python:**
```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, I'm {self.name}"

class Employee(Person):  # Inherit from Person
    def __init__(self, name, age, salary):
        super().__init__(name, age)  # Call parent constructor
        self.salary = salary

    def greet(self):
        # Override parent method
        return f"Hello, I'm {self.name}, employee earning ${self.salary}"

emp = Employee("Alice", 30, 75000)
print(emp.greet())
```

### Multiple Inheritance

**Python supports multiple inheritance** (Java uses interfaces, Kotlin uses interfaces):

```python
class Flyable:
    def fly(self):
        return "Flying!"

class Swimmable:
    def swim(self):
        return "Swimming!"

class Duck(Flyable, Swimmable):
    def quack(self):
        return "Quack!"

duck = Duck()
print(duck.fly())    # Flying!
print(duck.swim())   # Swimming!
print(duck.quack())  # Quack!
```

### Method Resolution Order (MRO)

```python
class A:
    def method(self):
        return "A"

class B(A):
    def method(self):
        return "B"

class C(A):
    def method(self):
        return "C"

class D(B, C):
    pass

d = D()
print(d.method())  # "B"
print(D.__mro__)  # Method Resolution Order
# (<class 'D'>, <class 'B'>, <class 'C'>, <class 'A'>, <class 'object'>)
```

## Encapsulation and Properties

Python doesn't enforce access control - it uses conventions:

```python
class BankAccount:
    def __init__(self, balance):
        self.balance = balance           # Public
        self._internal_id = 12345        # Protected (by convention)
        self.__secret_key = "xyz"        # Private (name mangling)

    def deposit(self, amount):
        self.balance += amount

account = BankAccount(1000)
print(account.balance)        # OK - public
print(account._internal_id)   # OK but discouraged - protected
# print(account.__secret_key) # AttributeError - name mangled to _BankAccount__secret_key
print(account._BankAccount__secret_key)  # Can still access!
```

### Properties (Getters/Setters)

**Java:**
```java
private int age;

public int getAge() {
    return age;
}

public void setAge(int age) {
    if (age >= 0) this.age = age;
}
```

**Kotlin:**
```kotlin
var age: Int = 0
    set(value) {
        if (value >= 0) field = value
    }
```

**Python:**
```python
class Person:
    def __init__(self, age):
        self._age = age  # "Private" by convention

    @property
    def age(self):
        """Getter"""
        return self._age

    @age.setter
    def age(self, value):
        """Setter with validation"""
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

person = Person(30)
print(person.age)  # Calls getter: 30
person.age = 31    # Calls setter
# person.age = -5  # Raises ValueError
```

### Read-Only Properties

```python
class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        return self._radius

    @property
    def area(self):
        """Computed property (read-only)"""
        return 3.14159 * self._radius ** 2

    @property
    def diameter(self):
        return self._radius * 2

circle = Circle(5)
print(circle.radius)   # 5
print(circle.area)     # 78.54
print(circle.diameter) # 10
# circle.area = 100    # AttributeError - no setter
```

## Special Methods (Magic Methods)

Python classes can define special methods for operator overloading and more:

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        """String representation for users (like toString())"""
        return f"Point({self.x}, {self.y})"

    def __repr__(self):
        """String representation for developers (debugging)"""
        return f"Point(x={self.x}, y={self.y})"

    def __eq__(self, other):
        """Equality comparison (==)"""
        return self.x == other.x and self.y == other.y

    def __add__(self, other):
        """Addition operator (+)"""
        return Point(self.x + other.x, self.y + other.y)

    def __len__(self):
        """Length (distance from origin)"""
        return int((self.x ** 2 + self.y ** 2) ** 0.5)

p1 = Point(1, 2)
p2 = Point(3, 4)

print(p1)           # Point(1, 2)
print(p1 == p2)     # False
print(p1 + p2)      # Point(4, 6)
print(len(p1))      # 2
```

### Common Special Methods

| Method | Purpose | Operator/Function |
|--------|---------|-------------------|
| `__init__` | Constructor | `obj = Class()` |
| `__str__` | User-friendly string | `str(obj)`, `print(obj)` |
| `__repr__` | Developer string | `repr(obj)` |
| `__eq__` | Equality | `obj1 == obj2` |
| `__lt__` | Less than | `obj1 < obj2` |
| `__add__` | Addition | `obj1 + obj2` |
| `__len__` | Length | `len(obj)` |
| `__getitem__` | Indexing | `obj[key]` |
| `__call__` | Callable | `obj()` |

## Abstract Base Classes

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    """Abstract base class"""

    @abstractmethod
    def make_sound(self):
        """Subclasses must implement this"""
        pass

    @abstractmethod
    def move(self):
        pass

    def sleep(self):
        """Concrete method"""
        return "Zzz..."

class Dog(Animal):
    def make_sound(self):
        return "Woof!"

    def move(self):
        return "Running on four legs"

# animal = Animal()  # TypeError - can't instantiate abstract class
dog = Dog()
print(dog.make_sound())  # Woof!
print(dog.sleep())       # Zzz...
```

## Composition Over Inheritance

```python
class Engine:
    def start(self):
        return "Engine started"

class Car:
    def __init__(self, model):
        self.model = model
        self.engine = Engine()  # Composition

    def start(self):
        return f"{self.model}: {self.engine.start()}"

car = Car("Tesla")
print(car.start())  # Tesla: Engine started
```

## Data Classes (Python 3.7+)

Simplify classes that mainly store data:

```python
from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0

    def total_value(self):
        return self.price * self.quantity

# Auto-generates __init__, __repr__, __eq__, etc.
p = Product("Book", 19.99, 5)
print(p)  # Product(name='Book', price=19.99, quantity=5)
print(p.total_value())  # 99.95
```

**Similar to Kotlin's data class:**
```kotlin
data class Product(val name: String, val price: Double, var quantity: Int = 0)
```

## Best Practices

1. **Use descriptive class names (PascalCase)**
   ```python
   class UserAccount:  # Good
       pass

   class user_account:  # Bad
       pass
   ```

2. **Keep classes focused (Single Responsibility)**
   ```python
   class User:  # Good - handles user data
       pass

   class UserValidator:  # Good - handles validation
       pass
   ```

3. **Use properties for computed values**
   ```python
   @property
   def full_name(self):
       return f"{self.first_name} {self.last_name}"
   ```

4. **Prefer composition over inheritance**

5. **Use dataclasses for simple data containers**

6. **Document with docstrings**
   ```python
   class Calculator:
       """
       A simple calculator class.

       Attributes:
           result (float): The current result
       """
       def add(self, x, y):
           """Add two numbers."""
           return x + y
   ```

---

**Previous:** [Module 05: Data Structures](../module_05_data_structures/README.md)
**Next:** [Module 07: Modules & Packages](../module_07_modules/README.md)
