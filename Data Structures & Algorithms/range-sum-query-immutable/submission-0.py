class NumArray:

    def __init__(self, nums: List[int]):
        self.storage = []
        totalSum = 0

        for n in nums:
            totalSum += n
            self.storage.append(totalSum)

    def sumRange(self, left: int, right: int) -> int:
        return self.storage[right] - self.storage[left - 1] if left > 0 else self.storage[right]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)


# [1, 2, 3, 4, 5] -> 9
# [1, 3, 6, 10, 15] -> 15 - 6 = 9

# [6, 3, 4, 8, 2] -> 15
# [6, 9, 13, 21, 23] -> 21 - 6 = 15
