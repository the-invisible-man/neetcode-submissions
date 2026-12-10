class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        totalSum = nums[0]
        keyTracker = collections.defaultdict(int)
        keyTracker[nums[0] % k] = 0
        keyTracker[0] = -1

        for i in range(1, len(nums)):
            n = nums[i]
            totalSum += n

            diff = totalSum % k

            if diff in keyTracker and i - keyTracker[diff] >= 2:
                return True

            if diff not in keyTracker:
                keyTracker[diff] = i

        return False
