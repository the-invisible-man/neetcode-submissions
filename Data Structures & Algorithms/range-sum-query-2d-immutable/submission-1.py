class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        rows = len(matrix)
        cols = len(matrix[0])

        self.computed = [[0] * cols for _ in range(rows)]

        for r in range(rows):
            for c in range(cols):
                self.computed[r][c] = matrix[r][c]

                if r:
                    self.computed[r][c] += self.computed[r-1][c]

                if c:
                    self.computed[r][c] += self.computed[r][c-1]

                if r and c:
                    self.computed[r][c] -= self.computed[r-1][c-1]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        a = 0
        b = 0
        c = 0

        if row1:
            a = self.computed[row1-1][col2]

        if col1:
            b = self.computed[row2][col1-1]

        if row1 and col1:
            c = self.computed[row1-1][col1-1]

        return self.computed[row2][col2] - a - b + c


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)