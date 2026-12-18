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

            # Non-zero nodes are skipped
            # When the starting position is
            # Blocked by a 1, the queue will empty
            # out and return -1
            if grid[r][c]:
                continue

            # If we've reached the end of the matrix
            # then return whatever number was already recorded
            if r == n - 1 and c == n - 1:
                return length

            # Iterate over each move in the grid
            for row_move, col_move in moves:
                cr, cc = row_move + r, col_move + c

                if (
                    # Check that we haven't already visited this node
                    (cr, cc) not in visited

                    # Check that this node is not out of bounds
                    and (min(cr, cc) >= 0
                    and max(cr, cc) < n 

                    # Check that this node is 0, meaning
                    # it's not a blocked node.
                    and grid[cr][cc] == 0)
                ):
                    # Add child node, record its length as
                    # being parent + 1
                    q.append((cr, cc, length + 1))

                    # Mark as visited
                    visited.add((cr, cc))

        # We reached the end of execution without
        # ever reaching our destination node
        return -1
