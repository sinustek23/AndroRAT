## 2024-07-22 - Inefficient String Concatenation in `recvall`

**Learning:** The `recvall` and `recvallShell` functions in `utils.py` use `+=` for string concatenation inside a `while` loop. This is a known performance anti-pattern in Python, as it creates a new string and copies the old content on each iteration, leading to O(n^2) complexity and high memory usage for large data transfers.

**Action:** When dealing with data accumulation in loops, append chunks to a list and use `b"".join()` (for bytes) or `"".join()` (for strings) at the end. This is significantly more performant.
