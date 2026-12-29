# Calendar Module

[https://www.hackerrank.com/challenges/calendar-module/problem](https://www.hackerrank.com/challenges/calendar-module/problem) · Easy

`calendar.weekday(year, month, day)` returns a 0-based index (Monday = 0), so I can index straight into `calendar.day_name` and call `.upper()`.

Watch the argument order: HackerRank gives `MM DD YYYY`, while `weekday()` expects `(year, month, day)`. `day_name` is also title-cased by default, so `.upper()` is required.

`Time: O(1), Space: O(1)` — constant-time date math and a fixed 7-element lookup.
