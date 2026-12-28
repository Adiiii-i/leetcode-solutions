# What's Your Name?

[https://www.hackerrank.com/challenges/whats-your-name/problem](https://www.hackerrank.com/challenges/whats-your-name/problem) · Easy

Just interpolate `first` and `last` into the greeting with an f-string and print it straight to stdout.

`Time: O(n), Space: O(n)` where `n` is the combined length of both strings, since the f-string allocates the formatted output.

Gotcha: the harness expects `print` instead of `return`, and watch the exact punctuation and casing (`!` right after `last` and lowercase `python`).
