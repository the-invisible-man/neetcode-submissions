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
        # Handles empty trees given by the tests
        if not root:
            return None

        prev = None
        head = None

        def dfs(node):
            # We will be mutating these vars from
            # the parent scope so "nonlocal".
            nonlocal prev, head

            # Handles the None children of leaf nodes. 
            if node is None:
                return None

            # Move left first
            dfs(node.left)

            # In order traversal of the tree

            # Each level manages its realtionship
            # with its ancestor node. Because the leftmost
            # node in the BST will be the first node in the
            # linked list, it has no ancestor so it has no
            # relationships to manage.
            # 
            if prev is not None:
                prev.right = node
                node.left = prev
            else:
                # "head" and "prev" are both set to none
                # at the same time. This is the only thing
                # we do with the head node during traversal
                head = node

            # Allows child nodes to manage the
            # relationship with their parent node.
            prev = node

            # Move right
            dfs(node.right)

        dfs(root)

        # Create cycle. Join the head node with the most recent
        # "prev" node. The last "prev" node is the tail of
        # the linked list because it was the last node we
        # explored in the inorder BST traversal.
        head.left = prev
        prev.right = head

        return head
