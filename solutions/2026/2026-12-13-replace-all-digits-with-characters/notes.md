# Replace All Digits with Characters

[https://leetcode.com/problems/replace-all-digits-with-characters/](https://leetcode.com/problems/replace-all-digits-with-characters/) · Easy

Strings are immutable in Python, so convert `s` to a list first and step through just the odd indices with `range(1, len(chars), 2)`.
Replace each digit by shifting the char right before it via `chr(ord(chars[i - 1]) + int(chars[i]))`, then join the list back into a string.
`Time: O(n), Space: O(n)` because of the list copy.
Quick gotcha: no wrap-around math or length check is needed since the problem guarantees odd indices are digits and the shifted char won't go past `'z'`.
