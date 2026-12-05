class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        budget = k
        l, r = 0, 0
        longest = 0

        while r <= len(nums) - 1:
            while nums[r] == 0 and budget == 0 and k != 0:
                if nums[l] == 0:
                    budget += 1

                l += 1

            if nums[r] == 0 and k > 0:
                budget -= 1
            elif nums[r] == 0:
                l += 1

            longest = max(longest, r - l + 1)
            r += 1

        return longest