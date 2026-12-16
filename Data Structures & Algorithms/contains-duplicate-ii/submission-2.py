class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        tracker = {}
        l = 0

        if k == 0:
            return False

        for r in range(len(nums)):
            while (r - l) > k:
                del tracker[nums[l]]
                l += 1

            if nums[r] in tracker and r - tracker[nums[r]] <= k:
                return True

            tracker[nums[r]] = r
            r += 1

        return False
