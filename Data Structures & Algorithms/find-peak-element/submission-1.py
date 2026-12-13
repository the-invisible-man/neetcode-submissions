class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            mid = (l + r) // 2

            left_n = nums[mid-1] if mid > 0 else float("-inf")
            right_n = nums[mid+1] if mid <= len(nums) - 2 else float("-inf")

            print(left_n)
            print(nums[mid])
            print(mid + 1)

            if left_n < nums[mid] > right_n:
                return mid

            if left_n > nums[mid]:
                r = mid
            else:
                l = mid + 1
    
