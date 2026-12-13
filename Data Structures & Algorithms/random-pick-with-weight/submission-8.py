from collections import deque
import random

class Solution:

    def __init__(self, weights: List[int]):
        self.bands = [0]

        for weight in weights:
            self.bands.append(self.bands[-1] + weight)

    def pickIndex(self) -> int:
        sumCeiling = -1

        # "random.random()" returns a uniformly distributed 
        # floating-point number with no parms ranging 0 - 1 
        # exclusive of the latter. (e.g. 0, 0.50, 0.98039)
        target = (self.bands[sumCeiling] * random.random())
        left, right = 1, len(self.bands)

        while left < right:
            mid = (left + right) // 2

            if self.bands[mid] <= target:
                left = mid + 1
            else:
                right = mid

        return left - 1
