from collections import deque
import random

class Solution:

    def __init__(self, w: List[int]):
        self.w = w
        self.ceiling = 0
        self.ranges = []

        prev_end = 0

        for i in range(len(w)):
            if w[i] == 0:
                continue

            start = prev_end
            end = start + w[i]

            self.ranges.append([start, end, i])
            self.ceiling += end - start

            prev_end = end

    def pickIndex(self) -> int:
        space = random.randint(0, self.ceiling)
        l, r = 0, len(self.ranges) - 1

        print(self.ranges)
        print(self.ceiling)

        # Use binary search to find the range
        while l <= r:
            mid = (l + r) // 2
            start, end, index = self.ranges[mid]

            if space >= start and space <= end:
                return index
            elif space > end:
                l = mid + 1
            else:
                r = mid - 1

# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()
