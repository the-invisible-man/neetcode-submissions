from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = set((0, 0))
        islands = 0

        def bfs(r, c):
            directions = [[-1, 0], [1, 0], [0, -1], [0, 1]]
            q = deque([(r, c)])

            while q:
                r, c = q.popleft()

                for dr, dc in directions:
                    ir, ic = r + dr, c + dc
                    if ir in range(rows) and ic in range(cols) and (ir, ic) not in visited and grid[ir][ic] == "1":
                        visited.add((ir, ic))
                        q.append((ir, ic))

        for r in range(rows):
            for c in range(cols):
                if (r, c) not in visited and grid[r][c] == "1":
                    islands += 1
                    bfs(r, c)

        return islands
