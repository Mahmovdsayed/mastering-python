# 01 - Basics, Syntax, Comments & Variables

Notes and examples from the first section of the [Mastering Python](https://www.youtube.com/playlist?list=PLDoPjvoNmBAyE_gei5d18qkfIe-Z8mocs) course.

## Lessons Covered

| File | Topic |
| --- | --- |
| [003_syntax.py](003_syntax.py) | `print()`, semicolons, and indentation |
| [004_comments.py](004_comments.py) | Single-line comments and docstrings |
| [006_data_types.py](006_data_types.py) | `type()` and built-in data types |
| [007_variables_partOne.py](007_variables_partOne.py) | Variables, naming rules, and `snake_case` |
| [008_variables_partTwo.py](008_variables_partTwo.py) | Dynamic typing, keywords, and multiple assignment |
| [009_escape_sequences.py](009_escape_sequences.py) | Escape sequences inside strings |
| [010_concatenation.py](010_concatenation.py) | String concatenation with `+` |

---

## Key Takeaways

### 1. Syntax & Indentation ([003_syntax.py](003_syntax.py))
- Use `print(...)` to output values.
- Multiple statements can be placed on one line with `;`, though one statement per line is standard.
- Python uses **indentation** (whitespace) to define code blocks (e.g., inside `if`). Mismatched indentation raises an `IndentationError`.

### 2. Comments & Docstrings ([004_comments.py](004_comments.py))
- Comments start with `#` and are ignored by Python at runtime.
- Common uses: file metadata, explaining *why* code exists, inline notes, and temporarily disabling code.
- Multiline strings (`"""..."""`) are used as **docstrings** to document files, modules, and functions.

### 3. Data Types & `type()` ([006_data_types.py](006_data_types.py))
Everything in Python is an object, and `type(obj)` returns its class:
- `int`: whole numbers (`10`, `-10`, `0`)
- `float`: decimal numbers (`100.5`, `-144.5`)
- `str`: text inside single or double quotes (`"hello world"`, `'Mahmoud'`)
- `list`: ordered, **mutable** collection (`[1, 2, 3]`)
- `tuple`: ordered, **immutable** collection (`(1, 2, 3)`)
- `dict`: key-value pairs (`{"One": 1, "Two": 2}`)
- `bool`: `True` or `False`
- `set`: unordered collection of **unique** items (`{1, 2, 3}`)
- `NoneType`: absence of a value (`None`)
- `complex`: complex numbers with real and imaginary parts (`3 + 5j`)

### 4. Variables — Part 1 ([007_variables_partOne.py](007_variables_partOne.py))
- Variables reference values in memory (`name = "Mahmoud"`).
- **Naming rules**:
  - Can start with a letter (`A-Z`, `a-z`) or underscore (`_`).
  - Cannot start with a number or special character (`@`, `#`, `$`, `%`).
  - Numbers are allowed after the first character (`user2`, `number_10`).
  - Case-sensitive (`name` and `Name` are different variables).
  - Cannot contain spaces or be a reserved keyword.
- Python executes top-to-bottom: using a variable before defining it raises a `NameError`.
- Convention: use `snake_case` for variable names (e.g., `first_name`, `total_price`).

### 5. Variables — Part 2 ([008_variables_partTwo.py](008_variables_partTwo.py))
- **Execution concepts**: source code, translation, compilation, runtime, and interpretation.
- **Dynamic typing**: no need to declare types; a variable can be reassigned to a different type at runtime.
- **Reserved keywords**: words with special meaning (`if`, `def`, `class`, etc.). List them anytime with `help("keywords")`.
- **Multiple assignment**:
  - Unpack values into variables: `a, b, c = 1, 2, 3` (mismatched counts raise a `ValueError`).
  - Assign one value to multiple variables: `x = y = z = 100`.

### 6. Escape Sequences ([009_escape_sequences.py](009_escape_sequences.py))
Special characters inside strings starting with `\`:
- `\n`: newline (line feed)
- `\t`: horizontal tab
- `\b`: backspace
- `\r`: carriage return (moves cursor to start of current line)
- `\\`, `\'`, `\"`: literal backslash, single quote, double quote
- `\` at the end of a line: line continuation (no newline added to output)
- `\xhh`, `\ooo`, `\uXXXX`, `\UXXXXXXXX`: hex, octal, and Unicode characters

### 7. String Concatenation ([010_concatenation.py](010_concatenation.py))
- Use `+` to combine strings (e.g., `msg + " " + lang`).
- Both sides of `+` must be strings — concatenating a `str` with an `int` (like `"hello" + 1`) raises a `TypeError`.

---

## Run an Example

```bash
python 01-basics/003_syntax.py
```
