from collections import defaultdict

class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefixSums = defaultdict(int)
        lSum, rSum, l, r = 0, 0, 0, len(nums) - 1
        lSumStore, rSumStore = [[0 for _ in range(len(nums))] for _ in range(2)]

        for l in range(len(nums)):
            lSum += nums[l]
            rSum += nums[r]

            lSumStore[l] = lSum
            rSumStore[r] = rSum

            l += 1
            r -= 1

        for index in range(len(lSumStore)):
            lSum, rSum = lSumStore[index], rSumStore[index]

            if lSum == rSum:
                return index

        return -1
