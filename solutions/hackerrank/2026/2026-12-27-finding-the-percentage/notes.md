# Finding the percentage

[https://www.hackerrank.com/challenges/finding-the-percentage/problem](https://www.hackerrank.com/challenges/finding-the-percentage/problem) · Easy

Store each student's scores in a dict keyed by name using `name, *line = input().split()` to unpack the name and scores, then look up `query_name` and average its list.

Gotcha: `round()` drops trailing zeros (e.g. `56.0` instead of `56.00`), so use `f"{...:.2f}"` to always force two decimal places.

Time: `O(n)` to parse and store the entries (`O(1)` lookup assuming fixed marks per student), Space: `O(n)` for the dict.
