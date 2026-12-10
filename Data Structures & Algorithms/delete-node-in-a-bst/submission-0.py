# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None:
            return None

        if root.val == key:
            if root.left is None and root.right is None:
                return None

            if root.left:
                self.insert(root.left, root.right)
                return root.left
            else:
                self.insert(root.right, root.left)
                return root.right

        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        else:
            root.right = self.deleteNode(root.right, key)
        
        return root

    def insert(self, root, new):
        if root is None or new is None:
            return

        if new.val < root.val:
            root.left = new if root.left is None else self.insert(root.left, new)
        else:
            root.right = new if root.right is None else self.insert(root.right, new)

        return root
