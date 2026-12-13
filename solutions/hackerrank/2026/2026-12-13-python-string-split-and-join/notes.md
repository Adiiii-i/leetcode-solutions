# String Split and Join

[https://www.hackerrank.com/challenges/python-string-split-and-join/problem](https://www.hackerrank.com/challenges/python-string-split-and-join/problem) · Easy

Just split on `" "` and join the pieces back with `"-"`. Strings are immutable in Python, so this creates an intermediate list and a new string rather than mutating in place.

One small gotcha: `line.split(" ")` behaves differently from bare `line.split()`. Passing `" "` explicitly keeps empty tokens for consecutive, leading, or trailing spaces (turning them into extra dashes), whereas bare `split()` collapses whitespace.

`Time: O(n), Space: O(n)`
