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
        level_p, level_q = 0, 0
        org_p, org_q = p, q

        while p or q:
            if p and q and p == q:
                return p

            if p:
                p = p.parent
                level_p += 1

            if q:
                q = q.parent
                level_q += 1

        diff = abs(level_p - level_q)
        ptr = org_p if level_p > level_q else org_q

        while diff > 0:
            ptr = ptr.parent
            diff -= 1

        other = org_q if level_p > level_q else org_p

        while ptr != other:
            ptr = ptr.parent
            other = other.parent

        return ptr
