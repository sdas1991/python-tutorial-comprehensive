# Interactive Python Tutorial for Java/Kotlin Developers

Welcome! This comprehensive tutorial is designed specifically for developers with Java or Kotlin backgrounds who want to master Python. Each module includes detailed explanations, comparisons with Java/Kotlin, hands-on exercises, and practical examples.

## 🎯 Learning Objectives

By completing this tutorial, you will:
- Understand Python's philosophy and how it differs from Java/Kotlin
- Master Python syntax, data structures, and control flow
- Write Pythonic code following best practices
- Leverage Python's powerful features (comprehensions, generators, decorators)
- Build object-oriented applications with Python's flexible OOP model
- Handle files, exceptions, and concurrent programming
- Test your code effectively
- Work with essential Python libraries

## 📚 Tutorial Structure

Each module contains:
- **README.md**: Theory, concepts, and Java/Kotlin comparisons
- **examples.py**: Runnable code demonstrations
- **exercises.py**: Hands-on practice problems
- **solutions.py**: Complete solutions with explanations

## 🗺️ Course Modules

### Foundation (Start Here!)
1. **[Module 01: Introduction & Setup](./module_01_introduction/README.md)**
   - Python philosophy and ecosystem
   - Installation and environment setup
   - Python vs Java/Kotlin: Key differences
   - Your first Python program

2. **[Module 02: Data Types & Variables](./module_02_data_types/README.md)**
   - Dynamic typing vs static typing
   - Numbers, strings, and booleans
   - Type inference and type hints
   - Variable naming and conventions

3. **[Module 03: Control Flow](./module_03_control_flow/README.md)**
   - If/elif/else statements
   - For and while loops
   - Range, enumerate, and zip
   - Break, continue, and else with loops

### Core Python
4. **[Module 04: Functions & Lambdas](./module_04_functions/README.md)**
   - Defining functions
   - Parameters: positional, keyword, default, *args, **kwargs
   - Lambda expressions
   - First-class functions and closures

5. **[Module 05: Data Structures](./module_05_data_structures/README.md)**
   - Lists (vs ArrayList/MutableList)
   - Tuples (immutable sequences)
   - Sets (vs HashSet)
   - Dictionaries (vs HashMap/Map)

6. **[Module 06: Object-Oriented Programming](./module_06_oop/README.md)**
   - Classes and objects
   - Constructors (__init__)
   - Inheritance and multiple inheritance
   - Encapsulation and properties

7. **[Module 07: Modules & Packages](./module_07_modules/README.md)**
   - Import system
   - Creating modules
   - Package structure
   - __init__.py and namespaces

### Intermediate Python
8. **[Module 08: Exception Handling](./module_08_exceptions/README.md)**
   - Try/except vs try/catch
   - Exception hierarchy
   - Custom exceptions
   - Finally and else clauses

9. **[Module 09: File I/O & Context Managers](./module_09_file_io/README.md)**
   - Reading and writing files
   - The 'with' statement
   - Context managers (vs try-with-resources)
   - Working with paths

10. **[Module 10: Comprehensions](./module_10_comprehensions/README.md)**
    - List comprehensions
    - Dictionary comprehensions
    - Set comprehensions
    - Generator expressions

11. **[Module 11: Iterators & Generators](./module_11_iterators_generators/README.md)**
    - Iterator protocol
    - Creating iterators
    - Generator functions (yield)
    - Generator expressions vs sequences

### Advanced Python
12. **[Module 12: Functional Programming](./module_12_functional/README.md)**
    - Map, filter, reduce
    - Higher-order functions
    - Partial functions
    - Immutability patterns

13. **[Module 13: Advanced OOP Features](./module_13_advanced_oop/README.md)**
    - Magic methods (__str__, __repr__, etc.)
    - Properties and descriptors
    - Class and static methods
    - Abstract base classes

14. **[Module 14: Concurrency & Async Programming](./module_14_concurrency/README.md)**
    - Threading vs Java threads
    - Multiprocessing
    - Async/await (vs Kotlin coroutines)
    - asyncio basics

### Professional Python
15. **[Module 15: Testing in Python](./module_15_testing/README.md)**
    - unittest framework
    - pytest basics
    - Mocking and fixtures
    - Test-driven development

16. **[Module 16: Best Practices & Type Hints](./module_16_best_practices/README.md)**
    - PEP 8 style guide
    - Type hints and mypy
    - Documentation (docstrings)
    - Code organization

17. **[Module 17: Essential Libraries](./module_17_libraries/README.md)**
    - requests (HTTP client)
    - pandas (data manipulation)
    - numpy basics
    - Common standard library modules

### Final Project
18. **[Capstone Project: REST API with Database](./capstone_project/README.md)**
    - Build a complete REST API
    - Database integration
    - Testing and documentation
    - Deploy your application

## 🚀 Getting Started

### Prerequisites
- Java or Kotlin programming experience
- Basic understanding of OOP concepts
- Command line familiarity

### Setup Instructions

1. **Clone this repository**
   ```bash
   git clone <repository-url>
   cd python-tutorial-comprehensive
   ```

2. **Install Python 3.9+**
   - Download from [python.org](https://www.python.org/downloads/)
   - Verify installation: `python --version` or `python3 --version`

3. **Create a virtual environment**
   ```bash
   python -m venv venv

   # On Windows
   venv\Scripts\activate

   # On macOS/Linux
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Start with Module 01**
   ```bash
   cd module_01_introduction
   ```

## 💡 How to Use This Tutorial

1. **Read the module README** - Understand the concepts and comparisons
2. **Study examples.py** - Run and modify the examples
3. **Complete exercises.py** - Practice what you learned
4. **Check solutions.py** - Compare your solutions (try exercises first!)
5. **Experiment** - Modify code, break things, learn by doing

## 📖 Running Code

### Run example files:
```bash
python module_XX_topic/examples.py
```

### Run exercises with automatic checking:
```bash
python module_XX_topic/exercises.py
```

### Run tests:
```bash
pytest module_XX_topic/
```

## 🔑 Key Differences from Java/Kotlin

| Feature | Java/Kotlin | Python |
|---------|-------------|--------|
| Typing | Static (compile-time) | Dynamic (runtime) with optional type hints |
| Syntax | Verbose, braces | Concise, indentation-based |
| Null Safety | Kotlin has built-in null safety | None type, no built-in null safety |
| Collections | ArrayList, HashMap, etc. | list, dict (built-in) |
| Lambdas | Limited (Java), Full (Kotlin) | First-class functions, lambdas |
| OOP | Single inheritance (Java) | Multiple inheritance |
| Concurrency | Threads, Kotlin coroutines | Threads, multiprocessing, asyncio |
| Package Manager | Maven/Gradle | pip/poetry |

## 🎓 Learning Tips

- **Think Pythonically**: Don't just translate Java/Kotlin code - embrace Python idioms
- **Use the REPL**: Python's interactive shell is great for experimentation
- **Read PEP 8**: Python has strong style conventions
- **Practice daily**: Complete at least one module exercise per day
- **Join the community**: Python has a welcoming community - ask questions!

## 📚 Additional Resources

- [Official Python Documentation](https://docs.python.org/3/)
- [PEP 8 Style Guide](https://pep8.org/)
- [Python Packaging Guide](https://packaging.python.org/)
- [Real Python Tutorials](https://realpython.com/)
- [Python Discord Community](https://pythondiscord.com/)

## 🤝 Contributing

Found an error or have a suggestion? Contributions are welcome! Please feel free to submit issues or pull requests.

## 📄 License

This tutorial is provided as-is for educational purposes.

---

**Ready to start?** Head over to [Module 01: Introduction & Setup](./module_01_introduction/README.md) and begin your Python journey!

Happy coding! 🐍
