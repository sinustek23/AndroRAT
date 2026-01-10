## 2024-06-25 - Inefficient string concatenation in loops
**Learning:** In Python, using `+=` to concatenate strings within a loop is inefficient due to the immutable nature of strings, which causes a new string to be created on each iteration. This leads to quadratic time complexity and high memory overhead, especially with many concatenations.
**Action:** When building a string iteratively, especially in performance-sensitive code like network receivers, use a list to append substrings and call `''.join(list)` at the end. This is significantly more efficient.

## 2024-06-25 - Do not commit build artifacts
**Learning:** Committing build artifacts, such as compiled binaries or `.dex` files, bloats the repository and is a serious anti-pattern. These files are not source code and should be excluded from version control.
**Action:** Always check the staging area before committing to ensure no build artifacts are included. Update the `.gitignore` file to automatically exclude common build directories and output files.
