class Solution:
    def lowestCommonAncestor(self, root, nodes):
        targets = set(nodes)
        stack = [(root, False)]
        results = []

        while stack:
            node, children_processed = stack.pop()

            # 1. Base case
            if node is None or node in targets:
                results.append(node)
                continue

            # 2. Schedule children for evaluation
            if not children_processed:
                stack.append((node, True))
                stack.append((node.right, False))
                stack.append((node.left, False))
                continue

            # 3. Evaluate children's results
            right = results.pop()
            left = results.pop()

            if left and right:
                results.append(node)
            else:
                results.append(left or right)

        return results.pop()
