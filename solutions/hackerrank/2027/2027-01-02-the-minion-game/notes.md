# The Minion Game

[https://www.hackerrank.com/challenges/the-minion-game/problem](https://www.hackerrank.com/challenges/the-minion-game/problem) · Medium

No need to actually generate or track substrings—that'll TLE on larger inputs. Any character at index `i` starts `n - i` substrings, and all of them go to whoever owns that starting letter (Kevin for vowels, Stuart for consonants).
So it's just a single pass adding `n - i` to the right player's score.
Gotcha: HackerRank guarantees uppercase, so `"AEIOU"` works as-is, and don't forget the `"Draw"` case when scores tie.
`Time: O(n), Space: O(1)`
