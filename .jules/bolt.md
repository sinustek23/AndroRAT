## 2025-05-14 - Python String Concatenation vs bytearray for Sockets
**Learning:** While CPython 3.x optimizes `buff += data` for strings when there's only one reference, `bytearray` is generally more predictable and efficient for accumulating binary data from sockets. More importantly, decoding chunks of UTF-8 data incrementally is dangerous as multi-byte characters can be split across chunks, leading to data loss if "ignore" is used.
**Action:** Always accumulate bytes in a `bytearray` or a list of bytes and decode once at the end (or after ensuring a complete UTF-8 sequence).

## 2025-05-14 - Termination Marker Search
**Learning:** Using `.replace("MARKER", "")` on a large buffer is $O(N)$ and memory-intensive as it scans the whole buffer and creates a copy. If the marker is known to be at the end, using `.endswith()` and slicing is much faster ($O(1)$ search).
**Action:** Use `.endswith()` and slicing to remove terminators from large data buffers.
