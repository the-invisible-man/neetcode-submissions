from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        q = deque([(0, 0, 1)])
        visited = set((0, 0))
        dirs = [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, -1], [-1, 1]]

        while q:
            r, c, length = q.popleft()

            if min(r, c) < 0 or max(r, c) >= n or grid[r][c]:
                continue

            if r == n - 1 and c == n - 1:
                return length

            for dr, dc in dirs:
                cr, cc = dr + r, dc + c

                if (cr, cc) not in visited and (min(cr, cc) >= 0 and max(cr, cc) < n and grid[cr][cc] == 0):
                    q.append((cr, cc, length + 1))
                    visited.add((cr, cc))

        return -1
