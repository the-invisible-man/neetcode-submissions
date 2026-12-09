"""
# Definition for a Node.
class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
"""

class Solution:
    def treeToDoublyList(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root:
            return root

        order = []

        def dfs(root):
            if root is None:
                return root

            dfs(root.left)
            order.append(root)
            dfs(root.right)

        dfs(root)

        newHead = order[0]

        for i in range(len(order)):
            if i < len(order) - 1:
                order[i].right = order[i+1]
                order[i+1].left = order[i]
            else:
                # Point last node to first node
                order[i].right = order[0]
                order[0].left = order[i]

        return newHead
