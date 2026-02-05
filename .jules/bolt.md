## 2026-02-05 - Optimized Socket Data Reception

**Learning:** Building large buffers from socket chunks using string concatenation (`buff += data`) in Python is inefficient ($O(N^2)$) and can lead to UTF-8 corruption if multi-byte characters are split across packets. Additionally, `.replace()` on large strings scans the entire buffer and creates a copy, which is memory-intensive.

**Action:**
1. Use `bytearray.extend()` for efficient buffer accumulation.
2. Accumulate bytes and decode once at the end of reception.
3. Use a larger buffer size (e.g., 16KB) to reduce the number of `recv` calls.
4. Use `.partition(terminator)[0]` for more efficient removal of trailing terminators in large data strings.
5. Ensure `select.select()` is called inside the loop to correctly handle timeouts for all chunks.
