class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        budget = k
        l = 0
        longest = 0

        for r, num in enumerate(nums):
            if num == 0:
                budget -= 1

            while budget < 0:
                if nums[l] == 0:
                    budget += 1
                l += 1

            longest = max(longest, r - l + 1)

        return longest
