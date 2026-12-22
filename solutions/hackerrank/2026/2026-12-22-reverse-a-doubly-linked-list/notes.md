# Reverse a doubly linked list

[https://www.hackerrank.com/challenges/reverse-a-doubly-linked-list/problem](https://www.hackerrank.com/challenges/reverse-a-doubly-linked-list/problem) · Easy

Walk the list once and swap `prev` and `next` on every node. Since the pointers are already flipped, you have to advance with `curr = curr.prev` instead of `curr.next`.

Keep updating `new_head = curr` on each step so you still have the last valid node once `curr` hits `None` (which also handles an empty list cleanly).

Time: O(n), Space: O(1)
