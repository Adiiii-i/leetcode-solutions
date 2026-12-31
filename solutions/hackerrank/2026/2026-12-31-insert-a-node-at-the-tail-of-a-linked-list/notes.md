# Insert a Node at the Tail of a Linked List

[https://www.hackerrank.com/challenges/insert-a-node-at-the-tail-of-a-linked-list/problem](https://www.hackerrank.com/challenges/insert-a-node-at-the-tail-of-a-linked-list/problem) · Easy

Walk from `head` until `curr.next` is `None`, then tack the new node onto the end and return `head`.

Gotcha: if the list is empty (`head is None`), `curr.next` blows up, so return the new node right away as the new head. Also make sure to stop at `curr.next is not None` instead of `curr is not None`, otherwise you walk off the end and lose the last node.

Time: `O(n)` to reach the tail, Space: `O(1)`.
