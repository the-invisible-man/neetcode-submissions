from collections import defaultdict

class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        totalSum = sum(nums)
        lSum = 0

        for i in range(len(nums)):
            rSum = totalSum - lSum - nums[i]

            if lSum == rSum:
                return i

            lSum += nums[i]

        return -1
