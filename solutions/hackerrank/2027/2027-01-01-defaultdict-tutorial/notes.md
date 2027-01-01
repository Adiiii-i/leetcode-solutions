# DefaultDict Tutorial

[https://www.hackerrank.com/challenges/defaultdict-tutorial/problem](https://www.hackerrank.com/challenges/defaultdict-tutorial/problem) · Easy

Map each word in group A to a list of its 1-based indices using `defaultdict(list)`, storing the indices as strings so `" ".join` works directly on lookup.

Make sure to check `word in indices` before indexing instead of relying on `defaultdict` truthiness, otherwise missing queries silently insert empty lists into the map. Also `.strip()` the inputs so trailing whitespace doesn't break lookups.

Time: `O(n + m)`, Space: `O(n)`
