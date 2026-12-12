# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        result = []

        def dfs(node, parentCul):
            current = parentCul * 10 + node.val

            if node.left is None and node.right is None:
                return current

            left = dfs(node.left, current) if node.left else 0
            right = dfs(node.right, current) if node.right else 0

            return left + right

        return dfs(root, 0)
