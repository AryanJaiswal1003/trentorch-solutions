# Python Strings: Searching & Cleanup

String methods are functions attached to the `str` type, called with dot syntax. Because strings are **immutable**, every method below returns a new string rather than modifying the original in place.

---

## 1. Case Methods

| Method | Result |
| :--- | :--- |
| `s.upper()` | Every letter converted to uppercase. |
| `s.lower()` | Every letter converted to lowercase. |
| `s.title()` | The first letter of each run of letters uppercase, the rest lowercase. |
| `s.capitalize()` | The first character uppercase, all other characters lowercase. |
| `s.swapcase()` | Uppercase letters become lowercase and lowercase become uppercase. |
| `s.casefold()` | An aggressive lowercase form intended for comparing text without regard to case. |

### Gotchas & Edge Cases

* **`capitalize()`**: Lowercases everything after the first character: `"pyTHON".capitalize()` returns `"Python"`.
* **`title()`**: Treats any non-letter character as a word boundary, including an apostrophe: `"they're".title()` returns `"They'Re"`.
* **`casefold()` vs `lower()`**: Some characters have no one-to-one lowercase form—the German `"ß"` lowercases to `"ß"`, but casefolds to `"ss"`. To compare two strings ignoring case, apply `casefold()` to both and compare the results.

### Case Predicates

Case tests return a `bool` and never mutate the string: `isupper()`, `islower()`, and `istitle()`. `isupper()` is `True` only if the string contains at least one letter and every letter is uppercase; digits and punctuation are ignored, so `"123".isupper()` is `False`.

> **Why this matters:** Normalizing text is the first step of most text pipelines, including tokenizers that feed language models.

---

## 2. Searching & Checking Content

### Locating Substrings

| Method / Expression | Behavior |
| :--- | :--- |
| `s.find(sub)` | Index of the first occurrence of `sub`, or `-1` if absent. |
| `s.rfind(sub)` | Index of the last occurrence of `sub`, or `-1` if absent. |
| `s.count(sub)` | Number of non-overlapping occurrences of `sub`. |
| `s.startswith(prefix)` | `True` if `s` begins with `prefix`. |
| `s.endswith(suffix)` | `True` if `s` ends with `suffix`. |
| `sub in s` | `True` if `sub` occurs anywhere in `s`. |

`find`, `rfind`, and `count` accept optional `start` and `end` arguments that limit the search to the slice `s[start:end]`:

```python
s = "banana"
s.find("an")        # 1
s.find("an", 2)     # 3      search from index 2 onward
s.count("an")       # 2
s.count("ana")      # 1      matches do not overlap: "ana" at 1 uses index 3
