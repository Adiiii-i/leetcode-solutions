# Nested Lists

[https://www.hackerrank.com/challenges/nested-list/problem](https://www.hackerrank.com/challenges/nested-list/problem) · Easy

Store each `[name, score]` pair in a list, then throw the scores into a set and sort them so `[1]` is the second lowest. Filter the names that match that score and sort them alphabetically before printing.

`Time: O(n log n), Space: O(n)` — sorting the unique scores and the matching names dominates, and we keep the student list plus the score set in memory.

Gotcha: deduplicate the scores before indexing `[1]`, otherwise ties at the bottom will just give you the lowest score again.
