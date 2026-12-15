# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:
        if root is None:
            return 0

        left, right = 0, 0
        val = root.val if root.val >= low and root.val <= high else 0

        if root.val < high:
            right = self.rangeSumBST(root.right, low, high)

        if root.val > low:
            left = self.rangeSumBST(root.left, low, high)

        return val + left + right