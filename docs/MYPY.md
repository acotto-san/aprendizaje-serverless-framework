# What is MyPy? 🕵️‍♂️

**MyPy** is a "static type checker" for Python.

### What does that mean?

Python is a **dynamic** language. Normally, you can do this and Python won't complain until you run the program and it explodes:

```python
def sum(a, b):
    return a + b

sum("hello", 5) # Error at runtime! You cannot sum text and numbers.
```

**MyPy** reads your code **BEFORE** running it (static) and looks for type errors.

### What is it for?

1.  **Find bugs early**: Warns you of silly errors before they reach production.
2.  **Living documentation**: By putting types (`a: int`), any programmer understands what the function expects.
3.  **Better autocomplete**: Your editor (VSCode) becomes smarter because it knows exactly what data type each variable is.

### Example

With MyPy activated and "type hints":
```python
def sum(a: int, b: int) -> int:
    return a + b

sum("hello", 5) 
# MyPy will yell at you here: 
# "Argument 1 to 'sum' has incompatible type 'str'; expected 'int'"
```

## Installation

In your virtual environment (uv):

```bash
uv pip install mypy
```

## Usage

Run the check on your code (`src`) and tests (`tests`) folders:

```bash
mypy src tests
```
