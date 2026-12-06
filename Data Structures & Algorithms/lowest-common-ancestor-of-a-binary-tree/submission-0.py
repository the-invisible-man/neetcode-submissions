# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if root is None:
            return None

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if (root.val == p.val or root.val == q.val) and (left or right):
            return root

        if left and right:
            return root

        if left and not right:
            return left

        if right and not left:
            return right

        if root.val == p.val or root.val == q.val:
            return root

        return None
