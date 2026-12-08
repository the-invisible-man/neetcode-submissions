class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        tracker = [0] * (len(grid) * len(grid[0]) + 1)
        highest, a, b, i = 0, 0, 0, 1

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                tracker[grid[r][c]] += 1

                current = max(tracker[grid[r][c]], highest)

                if current > highest:
                    highest = current
                    a = grid[r][c]

        while i < len(tracker):
            if tracker[i] == 0:
                b = i
                break

            i += 1

        return [a, b]

            