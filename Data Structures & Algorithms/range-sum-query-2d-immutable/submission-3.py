class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        rows = len(matrix)
        cols = len(matrix[0])

        self.computed = [[0] * (cols + 1) for _ in range(rows + 1)]

        for r in range(rows):
            for c in range(cols):
                self.computed[r+1][c+1] = (
                    matrix[r][c]
                    + self.computed[r][c+1]
                    + self.computed[r+1][c]
                    - self.computed[r][c]
                )

    def sumRegion(self, row1, col1, row2, col2):
        p = self.computed

        return (
            p[row2+1][col2+1]
            - p[row1][col2+1]
            - p[row2+1][col1]
            + p[row1][col1]
        )
