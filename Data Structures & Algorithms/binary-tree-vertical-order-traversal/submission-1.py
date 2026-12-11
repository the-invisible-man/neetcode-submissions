from collections import deque, defaultdict

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def verticalOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
    
        grouped = defaultdict(list)
        q = deque([(root, 0)])
        lowest = 0

        while q:
            total = len(q)

            while total > 0:
                node, position = q.popleft()
                grouped[position].append(node.val)
                lowest = min(lowest, position)

                if node.left:
                    q.append((node.left, position - 1))

                if node.right:
                    q.append((node.right, position + 1))

                total -= 1

        result = [[] for _ in range(len(grouped))]

        for key, val in grouped.items():
            result[key + abs(lowest)] = val

        return result
