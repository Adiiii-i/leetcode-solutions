# Binary Tree Inorder Traversal

[https://leetcode.com/problems/binary-tree-inorder-traversal/](https://leetcode.com/problems/binary-tree-inorder-traversal/) · Easy

Iterative inorder using an explicit stack to simulate recursion. Keep pushing `curr` and walking left until `None`, then pop, record `val`, and move right.

Gotcha: the outer loop needs `while curr or stack`—if you only check `stack` it never starts, and if you only check `curr` it exits as soon as you hit the leftmost `None`.

Time: O(n), Space: O(n) worst case for a skewed tree (`O(h)` for tree height).
