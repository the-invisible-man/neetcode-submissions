class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSum = collections.defaultdict(int)
        prefixSum[0] = 1
        totalSum = 0
        result = 0

        for n in nums:
            totalSum += n
            diff = totalSum - k

            result += prefixSum[diff]
            prefixSum[totalSum] += 1

        return result