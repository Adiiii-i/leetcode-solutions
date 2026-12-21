# Polar Coordinates (https://www.hackerrank.com/challenges/polar-coordinates/problem)

import cmath

z = complex(input().strip())
r, phi = cmath.polar(z)
print(r)
print(phi)
