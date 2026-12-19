# Merge two sorted linked lists

[https://www.hackerrank.com/challenges/merge-two-sorted-linked-lists/problem](https://www.hackerrank.com/challenges/merge-two-sorted-linked-lists/problem) · Easy

Keep a `dummy` node and a `tail` pointer so I don't have to special-case the first node. Walk both lists, link `tail.next` to whichever node is smaller, and advance that list along with `tail`.

When one list runs out, `tail.next = head1 or head2` hooks up the rest in one shot. Quick gotcha: return `dummy.next` (not `dummy`), and remember this mutates the original nodes in-place.

Time: O(n + m), Space: O(1)
