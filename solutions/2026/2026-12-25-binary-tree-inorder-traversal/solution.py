# Binary Tree Inorder Traversal (https://leetcode.com/problems/binary-tree-inorder-traversal/)

class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        res: list[int] = []
        stack: list[TreeNode] = []
        curr = root

        while curr or stack:
            while curr:
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            res.append(curr.val)
            curr = curr.right

        return res
