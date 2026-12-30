# Designer Door Mat

[https://www.hackerrank.com/challenges/designer-door-mat/problem](https://www.hackerrank.com/challenges/designer-door-mat/problem) · Easy

Build the top half using `str.center(m, "-")` with `".|." * (2 * i + 1)` for `i` in `range(n // 2)`, then mirror it with `top[::-1]` around the `"WELCOME"` line. Letting `center()` handle the dash padding saves a bunch of annoying offset math.

Watch out for the pattern count per row—it steps by 2 (`2 * i + 1`), not 1, and `n` is always odd so `n // 2` splits evenly.

`Time: O(n * m), Space: O(n * m)` since we construct and store all `n` rows of width `m` before joining.
