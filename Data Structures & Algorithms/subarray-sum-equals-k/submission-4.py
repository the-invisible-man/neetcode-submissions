from collections import defaultdict

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        totalSum = 0
        prefixSums = defaultdict(int)
        prefixSums[0] = 1
        result = 0

        for n in nums:
            totalSum += n

            diff = totalSum - k

            result += prefixSums[diff]
            prefixSums[totalSum] += 1

        return result
