class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        tracker = set()
        l = 0

        for r in range(len(nums)):
            while (r - l) > k:
                tracker.remove(nums[l])
                l += 1

            if nums[r] in tracker:
                return True

            tracker.add(nums[r])

        return False
