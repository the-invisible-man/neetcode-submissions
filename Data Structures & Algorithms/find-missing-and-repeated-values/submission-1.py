class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        n = len(grid) * len(grid[0])
        tracker = [0] * (n + 1)
        expected = n * (n + 1) // 2
        actual = 0
        a = 0

        for row in grid:
            for num in row:
                actual += num
                tracker[num] += 1

                if tracker[num] == 2:
                    a = num

        b = expected - actual + a

        return [a, b]
            