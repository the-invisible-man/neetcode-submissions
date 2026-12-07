"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None:
            return None

        node = head
        newHead = Node(node.val)
        newNode = newHead
        tracker = {node:newNode}

        while node:
            newNode.next = Node(node.next.val) if node.next else None

            if node.next:
                tracker[node.next] = newNode.next

            node = node.next
            newNode = newNode.next

        node = head
        newNode = newHead

        while node:
            if node.random in tracker:
                newNode.random = tracker[node.random]

            node = node.next
            newNode = newNode.next

        return newHead        