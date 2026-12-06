# Indexing & Slicing

`Beginner` | `python-strings` | `indexing`

Implement functions that read individual characters and sub-sections out of a string using indices and slices, including negative positions and steps.

---

## 1. Strings & Length

A string is an object of type `str` representing an ordered sequence of characters. Every character is itself a `str` object of length `1`, so there is no separate "character" type in Python.

* `len(s)` returns the number of characters in `s` as an `int`.

## 2. Indexing

Each character in a string has a position called an **index**:

* **Positive indices** start at `0` from the left (first character).
* **Negative indices** count from the right (end), so `-1` is the last character.

```text
 index      0    1    2    3    4    5
          ┌────┬────┬────┬────┬────┬────┐
 "python" │ p  │ y  │ t  │ h  │ o  │ n  │
          └────┴────┴────┴────┴────┴────┘
 negative  -6   -5   -4   -3   -2   -1

```

* `s[0]` evaluates to `"p"` and `s[-1]` evaluates to `"n"`.
* Accessing an index outside the valid range raises an `IndexError` (error handling is covered in the Errors sub-section).

---

## 3. Slicing (`start:stop:step`)

`s[start:stop:step]` builds a new string from characters at positions `start`, `start + step`, `start + 2*step`, ... **up to but not including** `stop`.

```python
s[1:4]      # "yth"   positions 1, 2, 3
s[:3]       # "pyt"   start defaults to the beginning
s[3:]       # "hon"   stop defaults to the end
s[-3:]      # "hon"   the last three characters
s[::2]      # "pto"   every second character
s[::-1]     # "nohtyp" negative step walks backward; whole string reversed

```

### Slicing Rules

* **Negative bounds:** A negative `start` or `stop` has `len(s)` added to it.
* **Out-of-range clamping:** A `start` or `stop` beyond the string boundaries is clamped to the valid range and never raises an error (unlike single-index lookup)—for example, `"abc"[1:100]` evaluates to `"bc"`.
* **Defaults by step direction:**
* With a **positive step**, defaults are `start = 0` and `stop = len(s)`.
* With a **negative step**, defaults are `start = len(s) - 1` and the slice walks backward past index `0`.


* **Non-zero step:** `step` cannot be `0`.
* **New object:** A slice always returns a new string object at a new memory address; the original string is never modified.

> **Where this matters later:** The `start:stop:step` slicing syntax is shared with Python lists and NumPy arrays for selecting regions of tensors.
