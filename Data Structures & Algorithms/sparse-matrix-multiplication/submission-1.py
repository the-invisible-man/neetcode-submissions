class Solution:
    def multiply(self, mat1: List[List[int]], mat2: List[List[int]]) -> List[List[int]]:
        ans = [[0] * len(mat2[0]) for _ in range(len(mat1))]
        nonzero = []

        for r in range(len(mat1)):
            for c in range(len(mat1[0])):
                if mat1[r][c]:
                    nonzero.append((r, c, mat1[r][c]))

        for r, c, val in nonzero:
            for j in range(len(mat2[0])):
                ans[r][j] += val * mat2[c][j]

        return ans
