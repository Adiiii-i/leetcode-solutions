# String Formatting

[https://www.hackerrank.com/challenges/python-string-formatting/problem](https://www.hackerrank.com/challenges/python-string-formatting/problem) · Easy

Compute the column width once from `len(f"{number:b}")` since binary is always the widest representation, then loop `1..number` and let f-string format specifiers (`d`, `o`, `X`, `b`) handle base conversion and right-alignment in one go.

Gotcha: hex has to be uppercase `X` (`x` outputs lowercase and fails), and nesting `{width}` inside the f-string avoids manual `.rjust()` calls on every column.

`Time: O(n log n), Space: O(log n)` (each of the `n` lines formats strings of width `O(log n)`).
