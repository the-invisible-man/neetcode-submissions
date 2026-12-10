class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        totalSum = 0
        keyTracker = collections.defaultdict(int)
        keyTracker[0] = -1

        for i in range(len(nums)):
            n = nums[i]
            totalSum += n

            diff = totalSum % k

            if diff in keyTracker and i - keyTracker[diff] >= 2:
                return True

            if diff not in keyTracker:
                keyTracker[diff] = i

        return False
