# Delete a Node

[https://www.hackerrank.com/challenges/delete-a-node-from-a-linked-list/problem](https://www.hackerrank.com/challenges/delete-a-node-from-a-linked-list/problem) · Easy

Handle `position == 0` up front by returning `llist.next`, since there's no previous node to rewire. Otherwise, walk `position - 1` steps to stop right before the target and bypass it with `curr.next = curr.next.next`.

Gotcha: if `position` is out of bounds, `curr.next` will hit `None` while walking (or right before the skip), so guard both places and return `llist` unchanged instead of crashing.

`Time: O(n), Space: O(1)`
