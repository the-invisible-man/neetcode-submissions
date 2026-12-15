from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        visited = set()
        q = deque([(0, 0, 1)])
        n = len(grid)
        moves = [
            [0, 1], [0, -1], [-1, 0], [1, 0],
            [1, 1], [-1, -1], [-1, 1], [1, -1]
        ]
                    
        while q:
            r, c, length = q.popleft()

            if grid[r][c]:
                continue

            if r == n - 1 and c == n - 1:
                return length

            for dr, dc in moves:
                cr, cc = dr + r, dc + c

                if (
                    # Check that we haven't already visited this node
                    (cr, cc) not in visited 
                    # Check that this node is not out of bounds
                    and (min(cr, cc) >= 0
                    and max(cr, cc) < n 
                    # Check that this node is 0
                    and grid[cr][cc] == 0)
                ):
                    q.append((cr, cc, length + 1))
                    visited.add((cr, cc))

        return -1
