# Left Rotation

[https://www.hackerrank.com/challenges/array-left-rotation/problem](https://www.hackerrank.com/challenges/array-left-rotation/problem) · Easy

Just slice at `d` and swap the two halves: `arr[d:] + arr[:d]`.

Gotcha: mod `d` by `len(arr)` first so rotations larger than the array still work, and guard `if not arr` beforehand to avoid `ZeroDivisionError` on an empty list.

Time: O(n), Space: O(n) since slicing allocates new lists (could do three in-place reversals if I ever needed O(1) space).
