# Polar Coordinates

[https://www.hackerrank.com/challenges/polar-coordinates/problem](https://www.hackerrank.com/challenges/polar-coordinates/problem) · Easy

Python's `complex()` parses strings like `1+2j` directly, so there's no need to split real and imaginary parts with regex.
Passing that to `cmath.polar(z)` gives `(r, phi)` in one shot.
Gotcha: `strip()` the input so trailing whitespace/newlines don't trip `complex()`, and keep in mind `phi` is returned in radians (`[-pi, pi]`).
Time: `O(1)`, Space: `O(1)`.
