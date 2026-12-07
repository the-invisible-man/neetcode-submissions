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
        tracker = {None: None}

        node = head

        while node:
            tracker[node] = Node(node.val)
            node = node.next

        node = head

        while node:
            tracker[node].next = tracker[node.next]
            tracker[node].random = tracker[node.random]
            node = node.next

        return tracker[head]
       