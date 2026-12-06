# Immutability & Concatenation

`Intermediate` | `python-strings` | `mutation` | `performance`

Implement functions that produce a "modified" version of a string while leaving the original untouched, build strings with `+`, `+=`, and `*`, and model how much copying repeated concatenation performs.

---

## 1. Why Strings Are Immutable

`str` is an immutable type: the object at a given memory address can never be changed after it is created. Attempting item assignment directly raises a `TypeError`:

```python
s = "hello"
s[0] = "J"      # TypeError: 'str' object does not support item assignment

```

Every operation that appears to modify a string builds a new string object and returns it. The original string remains unchanged; a variable only points to the new result if you explicitly reassign it.

### Key Consequences

* **Aliases are always safe:** If `y = s`, both names reference the same object. Because the underlying string cannot change, operations involving `s` never alter what `y` sees.
* **String methods never mutate in place:** Calling `s.upper()` returns a new string. Evaluating it alone without saving or reassigning the result has no lasting effect.

### "Modifying" a Character via Slicing

To replace a character or insert text at a position, construct a new string from slices of the original:

```python
s = "hello"
s_new = "J" + s[1:]   # "Jello" (s is still "hello")

```

> **Where this matters later:** Immutability allows strings to be hashed as dictionary keys and set elements. The same "returns a new object" convention appears in NumPy, where many operations produce new arrays while a subset modifies data in place.

---

## 2. Concatenation & Its Cost

* **`+` (concatenation):** Combines two strings into a new string containing the left operand followed by the right.
* **`*` (repetition):** Repeats a string an integer number of times; zero or negative counts produce an empty string `""`.
* **`+=` (augmented assignment):** Shorthand for `s = s + t`. With strings, this is **not** in-place mutation—it creates a new string and rebinds `s` to the new object.

```python
result = ""
for word in ["a", "b", "c"]:
    result += word

```

Each iteration builds a new string containing the accumulated `result` plus `word`, then reassigns `result` to that new string.

### Cost Model for Repeated Concatenation

Writing a new string of length $L$ requires writing $L$ characters. Appending $n$ pieces of length $p$ one at a time in a loop writes:

$$\sum_{k=1}^{n} k \cdot p = p \cdot \frac{n(n + 1)}{2}$$

Total character writes grow quadratically with $n$—increasing the number of pieces by $10\times$ roughly multiplies the copying work by $100\times$. While CPython includes an internal optimization that can sometimes resize a string in place when reference count is $1$, the Python language specification does not guarantee this behavior, so code should not rely on it.

> **Where this matters later:** Repeatedly growing a structure by allocating a new copy on each step—rather than collecting pieces and materializing once—carries directly into performance-sensitive code in NumPy and PyTorch.

---
