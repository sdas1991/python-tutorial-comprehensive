# Getting Started with Python Tutorial

Welcome to the Interactive Python Tutorial for Java/Kotlin Developers! This guide will help you get started quickly.

## Quick Start (5 Minutes)

### 1. Check Python Installation

```bash
python --version
# or
python3 --version
```

**Need to install?** Download from [python.org](https://www.python.org/downloads/) (Python 3.9+)

### 2. Clone and Setup

```bash
# Navigate to the tutorial directory
cd python-tutorial-comprehensive

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Start Learning!

```bash
# Go to Module 01
cd module_01_introduction

# Read the README
cat README.md
# or open in your editor

# Run examples
python examples.py

# Try exercises
python exercises.py

# Check solutions (after attempting exercises!)
python solutions.py
```

## Learning Path

### Week 1: Python Fundamentals
- **Day 1-2**: Module 01 (Introduction) + Module 02 (Data Types)
- **Day 3-4**: Module 03 (Control Flow) + Module 04 (Functions)
- **Day 5-6**: Module 05 (Data Structures)
- **Day 7**: Review and practice

### Week 2: Object-Oriented Python
- **Day 1-3**: Module 06 (OOP)
- **Day 4**: Module 07 (Modules & Packages)
- **Day 5**: Module 08 (Exception Handling)
- **Day 6**: Module 09 (File I/O)
- **Day 7**: Review and build a small project

### Week 3: Advanced Features
- **Day 1-2**: Module 10 (Comprehensions)
- **Day 3**: Module 11 (Iterators & Generators)
- **Day 4**: Module 12 (Functional Programming)
- **Day 5-6**: Module 13 (Advanced OOP)
- **Day 7**: Review

### Week 4: Professional Python
- **Day 1-2**: Module 14 (Concurrency)
- **Day 3-4**: Module 15 (Testing)
- **Day 5**: Module 16 (Best Practices)
- **Day 6**: Module 17 (Essential Libraries)
- **Day 7**: Start Capstone Project

### Week 5-6: Capstone Project
- Build your REST API project
- Apply everything you've learned
- Get feedback and iterate

## Study Tips

### 1. Active Learning
Don't just read - **type the code yourself!**

```python
# Don't just read this
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Type it in Python REPL or a file
# Modify it, break it, fix it
```

### 2. Use the Python REPL

The interactive shell is your best friend:

```bash
$ python
>>> 2 + 2
4
>>> name = "Python"
>>> f"Hello, {name}!"
'Hello, Python!'
>>> help(str)  # Get help on any object
>>> dir(str)   # See available methods
>>> exit()
```

### 3. Complete ALL Exercises

Each module has exercises. **Don't skip them!**

1. Read the module README
2. Study examples.py
3. Attempt exercises.py yourself
4. Only then check solutions.py

### 4. Build Projects

After every few modules, build something:
- Module 05: Todo list (using lists and dicts)
- Module 06: Simple OOP project (Library system)
- Module 08: Error-handling CLI tool
- Module 10: Data processing script
- Final: Capstone project

### 5. Join the Community

- [Python Discord](https://pythondiscord.com/)
- [r/learnpython](https://reddit.com/r/learnpython)
- [Stack Overflow](https://stackoverflow.com/questions/tagged/python)

## Common Questions

### "How is this different from Java?"

Key differences:
- **Dynamic typing**: No type declarations (though type hints exist)
- **Indentation matters**: No braces, use 4 spaces
- **Interactive**: REPL for quick experiments
- **Concise**: Less boilerplate code
- **Flexible**: Duck typing, first-class functions

### "What about Kotlin similarities?"

Python shares with Kotlin:
- String templates (f-strings vs string interpolation)
- Null safety concepts (None vs null)
- Collection operations (comprehensions vs collection functions)
- Functional features (lambdas, higher-order functions)

### "Do I need to forget Java/Kotlin?"

**No!** Your Java/Kotlin knowledge helps:
- OOP concepts transfer directly
- Many patterns are similar
- Design principles are the same
- Testing philosophy is identical

But embrace Python's idioms - don't just translate Java to Python!

### "How long will this take?"

- **Basic proficiency**: 2-3 weeks (1-2 hours/day)
- **Intermediate level**: 4-6 weeks
- **Comfortable**: 2-3 months
- **Mastery**: 6+ months of practice

Remember: **Consistent practice > marathon sessions**

## Recommended Tools

### Editors/IDEs

1. **PyCharm** (JetBrains)
   - Familiar if you use IntelliJ/Android Studio
   - Professional for web development
   - Community edition is free

2. **VS Code** (Microsoft)
   - Lightweight and fast
   - Excellent Python extension
   - Free and open source

3. **Jupyter Notebooks**
   - Great for learning and data science
   - Interactive coding environment

### Essential Extensions/Tools

- **black**: Code formatter
- **mypy**: Static type checker
- **pylint**: Linter
- **pytest**: Testing framework
- **ipython**: Enhanced REPL

Install all at once:
```bash
pip install black mypy pylint pytest ipython
```

## Troubleshooting

### "python: command not found"

Try `python3` instead, or ensure Python is in your PATH.

### "pip: command not found"

Use `python -m pip` instead of `pip`:
```bash
python -m pip install requests
```

### "Virtual environment not activating"

On Windows, you might need to allow script execution:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### "Import errors"

Make sure you:
1. Activated your virtual environment
2. Installed requirements: `pip install -r requirements.txt`
3. Are in the correct directory

### "Code isn't working"

1. Check indentation (must be consistent)
2. Verify parentheses/brackets match
3. Check Python version (3.9+ required)
4. Read error messages carefully

## Best Practices from Day 1

### 1. Use Virtual Environments

**Always** create a virtual environment per project:
```bash
python -m venv venv
source venv/bin/activate
```

### 2. Follow PEP 8

Python's style guide:
- 4 spaces for indentation (not tabs!)
- snake_case for variables and functions
- PascalCase for classes
- UPPER_SNAKE_CASE for constants

### 3. Write Docstrings

```python
def calculate_total(items):
    """
    Calculate the total price of items.

    Args:
        items: List of items with price attribute

    Returns:
        Total price as float
    """
    return sum(item.price for item in items)
```

### 4. Use Type Hints

```python
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

### 5. Test Your Code

Write tests from the beginning:
```python
def test_calculate_total():
    items = [Item(price=10), Item(price=20)]
    assert calculate_total(items) == 30
```

## Next Steps

1. **Read** [Module 01: Introduction & Setup](./module_01_introduction/README.md)
2. **Install** Python and setup your environment
3. **Start** coding - run the examples
4. **Practice** - complete the exercises
5. **Build** - create small projects

## Resources

### Official Documentation
- [Python Docs](https://docs.python.org/3/)
- [Python Tutorial](https://docs.python.org/3/tutorial/)
- [PEP 8 Style Guide](https://pep8.org/)

### Books (for Java/Kotlin Devs)
- "Python for Java Developers"
- "Effective Python" by Brett Slatkin
- "Fluent Python" by Luciano Ramalho

### Online Resources
- [Real Python](https://realpython.com/)
- [Python Morsels](https://www.pythonmorsels.com/)
- [Talk Python Podcast](https://talkpython.fm/)

### Practice Platforms
- [LeetCode](https://leetcode.com/)
- [HackerRank](https://www.hackerrank.com/domains/python)
- [Exercism](https://exercism.org/tracks/python)

## Getting Help

Stuck? Here's how to get help:

1. **Read error messages** - Python's errors are usually clear
2. **Use help()** - `help(function_name)` in Python
3. **Search** - Google the error message
4. **Ask** - StackOverflow, Reddit, Discord
5. **Debug** - Use print() or pdb debugger

### How to Ask Good Questions

When asking for help:
1. Describe what you're trying to do
2. Show the code you tried
3. Include the full error message
4. Explain what you've already tried

## Ready?

You're all set! Head to **[Module 01: Introduction & Setup](./module_01_introduction/README.md)** and begin your Python journey.

**Remember:** Every expert was once a beginner. Take it step by step, practice daily, and you'll be writing Pythonic code in no time!

Happy coding! 🐍
