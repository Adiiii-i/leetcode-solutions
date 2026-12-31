# Lists

[https://www.hackerrank.com/challenges/python-lists/problem](https://www.hackerrank.com/challenges/python-lists/problem) · Easy

Skipped the giant `if/elif` chain by dispatching list methods directly with `getattr(lst, cmd)(*map(int, args))`, only special-casing `print` since it's a built-in rather than a `list` method.

Gotcha: this assumes every command name matches a valid `list` method and all arguments parse as `int`—neat shortcut here, but not something to use on untrusted input.

Time: `O(N^2 log N)` worst case if `sort` runs on every step (`O(1)`–`O(N)` for the rest), Space: `O(N)` for the list.
