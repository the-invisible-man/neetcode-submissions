from collections import deque, defaultdict

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def verticalOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []

        q = deque([(root, 0)])
        left_most = 0
        tracker = defaultdict(list)

        while q:
            node, column = q.popleft()

            tracker[column].append(node.val)

            left_most = min(left_most, column)

            if node.left:
                q.append((node.left, column - 1))

            if node.right:
                q.append((node.right, column + 1))

        result = [[] for _ in range(len(tracker))]

        for key, l in tracker.items():
            result[key - left_most] = l

        return result
        