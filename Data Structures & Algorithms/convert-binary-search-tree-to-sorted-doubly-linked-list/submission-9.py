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

            # Connect the current node to its inorder predecessor.
            # Because inorder traversal of a BST visits nodes in
            # sorted order, prev is always the preceding node
            # in our resulting doubly linked list.
            #
            # The first node (left most) doesn't have a predecessor.
            if prev is not None:
                prev.right = node
                node.left = prev
            else:
                # The first node visited is the smallest element
                # in the BST and becomes the head of the list.
                head = node

            # Allows child nodes in the linked list to manage the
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
