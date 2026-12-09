"""
# Definition for a Node.
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
"""

class Solution:
    def lowestCommonAncestor(self, p: 'Node', q: 'Node') -> 'Node':
        # traverse up parent of both at the same time
        # if one reaches the root, that's the LCA
        # check if both are at the same note
        # check hashmap, return node when hit
        tracker = set()

        p_parent = p
        q_parent = q

        while p or q:
            if p and q and p.val == q.val:
                return p

            if p in tracker and p is not None:
                return p

            if q in tracker and q is not None:
                return q

            tracker.add(p)
            tracker.add(q)

            if p:
                p = p.parent

            if q:
                q = q.parent
