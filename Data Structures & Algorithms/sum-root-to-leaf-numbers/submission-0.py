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
            nonlocal result

            current = parentCul * 10 + node.val

            if node.left is None and node.right is None:
                result.append(current)
                return

            if node.left:
                dfs(node.left, current)

            if node.right:
                dfs(node.right, current)

        dfs(root, 0)

        return sum(result)
