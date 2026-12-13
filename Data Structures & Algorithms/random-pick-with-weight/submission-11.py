import random

class Solution:

    def __init__(self, weights: List[int]):
        self.bands = [0]

        for weight in weights:
            # Write about how zero
            # probability items are handled
            self.bands.append(self.bands[-1] + weight)

    def pickIndex(self) -> int:
        totalSum = self.bands[-1]

        # "random.random()" returns a uniformly distributed 
        # floating-point number with no parms ranging 0 - 1 
        # exclusive of the latter. (e.g. 0, 0.50, 0.98039)
        target = (totalSum * random.random())
        left, right = 1, len(self.bands)

        # Each weight represents the size of a region on a dartboard.
        # The original weights need not be sorted, but their cumulative
        # boundaries are naturally ordered.
        #
        # Find the first boundary strictly greater than target,
        # identifying the region where our random dart landed.
        while left < right:
            mid = (left + right) // 2

            if self.bands[mid] <= target:
                left = mid + 1
            else:
                right = mid

        # When left and right converge, we've found the first
        # cumulative boundary strictly greater than target.
        #
        # Because self.bands starts with an artificial 0,
        # each band's upper boundary is stored one index
        # ahead of its corresponding weight in the original array.
        #
        # Subtract 1 to map the boundary index back to the
        # original weight index.
        return left - 1
