# Generate Test Code and Documentation

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Testing](https://img.shields.io/badge/Testing-pytest-green)
![Course](https://img.shields.io/badge/HAMK-AI%20Tools-orange)
![License](https://img.shields.io/badge/License-Educational-lightgrey)

**Author:** Kalle Sepponen
**Course:** HAMK – AI Tools
**Assignment:** Generate Test Code and Documentation

---

# Project Overview

This repository contains a Python example project created for the HAMK AI course assignment **"Generate Test Code and Documentation"**.

The goal of the assignment was to use AI tools to generate **unit tests** and **documentation** for an existing code module.

The project includes a Python utility module for **text processing** and **floating-point number handling**, together with a comprehensive unit test suite.

Special attention was given to **edge cases** that are often missed by AI-generated test code.

Examples include:

* Unicode characters such as **Chinese** and **Arabic**
* **Very long string inputs**
* Floating point special values such as `inf`, `-inf`, and `NaN`

The code follows Python style conventions inspired by **PEP 8** and documentation practices compatible with **PEP 287**.

---

# Assignment Description

The purpose of this assignment is to:

1. Select a piece of code that

   * contains at least **50 lines of code**
   * includes at least **4 functions or methods**

2. Use **AI tools** to generate

* comprehensive **unit tests**
* **documentation**

3. Ensure that the tests include **edge cases** that are often missed by AI tools.

Examples of edge cases:

* non-Latin characters (Chinese, Arabic)
* very long string input
* floating point values such as `inf`, `-inf`, and `NaN`

---

# Project Structure

```text
test-code-project/
│
├── text_utils.py
├── test_text_utils.py
└── README.md
```

### Main Module

`text_utils.py`

Contains helper functions for text normalization, analysis and numeric classification.

Functions included:

* `normalize_text(text)`
* `count_words(text)`
* `is_palindrome(text)`
* `safe_divide(a, b)`
* `classify_float(value)`

---

# Example Usage

```python
from text_utils import normalize_text, count_words, is_palindrome

text = "  Hello   World  "

print(normalize_text(text))
print(count_words(text))
print(is_palindrome("Never odd or even"))
```

Example output:

```text
hello world
2
True
```

---

# Running the Tests

## 1 Install pytest

```bash
pip install pytest
```

## 2 Run the tests

```bash
pytest -v
```

or

```bash
python -m pytest -v
```

---

# Example Test Output

```text
============================= test session starts =============================
collected 26 items

test_text_utils.py::test_normalize_text_basic PASSED
test_text_utils.py::test_normalize_text_unicode PASSED
test_text_utils.py::test_count_words_basic PASSED
...
============================== 26 passed ===============================
```

---

# Edge Cases Covered

The test suite includes cases such as:

* empty strings
* strings containing multiple spaces
* Arabic text
* Chinese text
* extremely long input strings
* invalid input types
* division by zero
* `math.inf`
* `-math.inf`
* `math.nan`

---

# Documentation Style

The project aims to follow Python best practices:

* **PEP 8** — Python style guide
* **PEP 287** — documentation and docstring conventions

Each function includes structured docstrings explaining:

* parameters
* return values
* possible exceptions

---

# Learning Goals

This project demonstrates how AI can assist in software development tasks such as:

* generating Python utility code
* writing structured documentation
* creating comprehensive unit tests
* identifying and testing edge cases

---

# Notes

This project was created for educational purposes as part of the **HAMK AI Tools course**.
