class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        tracker = {}

        for idx, val in enumerate(nums):
            if val in tracker:
                if abs(idx - tracker[val]) <= k:
                    return True
                else:
                    tracker[val] = idx
            else:
                tracker[val] = idx

        return False