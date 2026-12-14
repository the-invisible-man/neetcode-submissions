class Solution:
    def lowestCommonAncestor(self, root: TreeNode, nodes: List[TreeNode]) -> TreeNode:
        wanted = set(nodes)
        stack = [(root, False)]
        results = []

        while stack:
            node, visited = stack.pop()
            if node is None or node in wanted:
                results.append(node)
            elif not visited:
                stack.append((node, True))
                stack.append((node.right, False))
                stack.append((node.left, False))
            else:
                right_res = results.pop()
                left_res = results.pop()
                if left_res and right_res:
                    results.append(node)
                else:
                    results.append(left_res or right_res)

        return results[-1]
