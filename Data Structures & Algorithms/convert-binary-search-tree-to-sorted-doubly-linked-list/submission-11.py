"""
# Definition for a Node.
class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
"""

class Solution:
    def treeToDoublyList(self, root: 'Node') -> 'Node':
        if root is None:
            return

        head, prev = None, None

        def dfs(node):
            nonlocal head, prev

            if node is None:
                return None

            dfs(node.left)

            if prev:
                prev.right = node
                node.left = prev
            elif head is None:
                head = node

            prev = node

            dfs(node.right)

        dfs(root)

        head.left = prev
        prev.right = head

        return head
