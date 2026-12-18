# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        longest = 0

        def helper(root):
            nonlocal longest

            if root is None:
                return 0

            right = helper(root.right)
            left = helper(root.left)

            longest = max(longest, right + left)

            return 1 + max(right, left)

        helper(root)

        return longest
