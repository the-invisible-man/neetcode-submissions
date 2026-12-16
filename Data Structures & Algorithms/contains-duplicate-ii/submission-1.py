class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        tracker = {}

        for idx, val in enumerate(nums):
            if val in tracker and idx - tracker[val] <= k:
                return True

            tracker[val] = idx

        return False
