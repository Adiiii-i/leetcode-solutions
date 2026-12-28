# Collections.namedtuple()

[https://www.hackerrank.com/challenges/py-collections-namedtuple/problem](https://www.hackerrank.com/challenges/py-collections-namedtuple/problem) · Easy

Define the `Student` `namedtuple` dynamically from the header line so I can just grab `.MARKS` by attribute instead of tracking column indices. Unpacking each row with `*input().split()` inside a generator keeps the sum streaming in one pass without storing all the records.

`Time: O(n), Space: O(1)` (constant number of columns).

Gotcha: attribute lookup is case-sensitive (`.MARKS` has to match the header exactly), and `*input().split()` will raise a `TypeError` if any row has missing or extra whitespace-separated fields.
