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
        if not root:
            return None

        prev = None
        head = None

        def dfs(node):
            nonlocal prev, head

            if node is None:
                return None

            dfs(node.left)

            if prev is not None:
                prev.right = node
                node.left = prev
            else:
                head = node

            prev = node

            dfs(node.right)

        dfs(root)

        # Create cycle
        head.left = prev
        prev.right = head

        return head
