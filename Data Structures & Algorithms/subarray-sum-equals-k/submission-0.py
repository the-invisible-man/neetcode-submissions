class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        totalSum = 0
        prefixSums = {0:1}
        result = 0

        for n in nums:
            totalSum += n
            diff = totalSum - k

            result += prefixSums.get(diff, 0)
            prefixSums[totalSum] = prefixSums.get(totalSum, 0) + 1

        return result