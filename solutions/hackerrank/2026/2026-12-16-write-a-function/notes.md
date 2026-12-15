# Write a function

[https://www.hackerrank.com/challenges/write-a-function/problem](https://www.hackerrank.com/challenges/write-a-function/problem) · Medium

Gregorian leap year check in a single boolean expression: divisible by 4, except century years (`% 100 == 0`) only count if they're also divisible by 400.

Time: O(1), Space: O(1).

Quick gotcha: forgetting the `% 400 == 0` override (e.g. 1900 isn't a leap year, 2000 is) or dropping the parentheses around the `or` clause and letting `and` bind tighter.
