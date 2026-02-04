## 2025-05-14 - [Socket Buffer Optimization]
**Learning:** Using `bytearray` for accumulating large socket buffers is significantly more efficient than string concatenation in Python. Additionally, delaying UTF-8 decoding until the entire message is received prevents corruption when multi-byte characters are split across packets.
**Action:** Always prefer `bytearray` for network buffer accumulation and perform decoding/processing only after the full payload (or a complete character sequence) is received.

## 2025-05-14 - [Split Terminator Detection]
**Learning:** Simple string searching in the last received chunk (`while "END123" not in data`) is insufficient and buggy as the terminator can be split across two `recv` calls.
**Action:** Implement boundary checks (e.g., `buff[-11:]`) or search the entire accumulated buffer (cautiously, for performance) to ensure terminators are not missed.

## 2025-05-14 - [Efficient Search and Replace in Large Buffers]
**Learning:** `.replace("term", "")` on large buffers (like images/video) is (N)$ and memory-intensive as it creates a full copy of the data.
**Action:** Use `endswith()` and slicing (`[:-len(term)]`) when the terminator is expected only at the end of the buffer.
