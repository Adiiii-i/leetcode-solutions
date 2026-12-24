# Cycle Detection

[https://www.hackerrank.com/challenges/detect-whether-a-linked-list-contains-a-cycle/problem](https://www.hackerrank.com/challenges/detect-whether-a-linked-list-contains-a-cycle/problem) · Medium

Floyd's tortoise and hare: start `slow` and `fast` at `head`, move `slow` by 1 and `fast` by 2, and if there's a cycle `fast` eventually laps `slow`.
Check `while fast and fast.next` so `fast.next.next` doesn't crash at the tail, and check `slow is fast` *after* advancing since they both start on `head`.
Also note this version returns `1`/`0` instead of `True`/`False`.
`Time: O(n), Space: O(1)`
