# Python Loops

## Test Result — 2026-09-16

- Score: 3/5
- Result: Needs review

### Strengths

- Understands that a `while` loop continues while its condition is true.
- Knows that `break` ends a loop and `continue` skips to the next iteration.
- Correctly traced a loop that breaks when `i == 3`.

### Review Topics

- A `for` loop iterates over the items in an iterable; it does not repeatedly test a condition in the same way a `while` loop does.
- `range(3)` produces `0`, `1`, and `2`, because the stop value is excluded.
- Python uses `enumerate()` to access both indexes and values:

```python
for index, value in enumerate(items):
    print(index, value)
```
