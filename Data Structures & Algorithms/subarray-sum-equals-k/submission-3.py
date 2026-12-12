from collections import defaultdict

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        totalSum = 0
        prefixSum = defaultdict(int)
        prefixSum[0] = 1
        results = 0

        for n in nums:
            totalSum += n
            diff = totalSum - k

            results += prefixSum[diff]
            prefixSum[totalSum] += 1

        return results