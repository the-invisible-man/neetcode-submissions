class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSums = collections.defaultdict(int)
        prefixSums[0] = 1
        totalSum = 0
        result = 0

        for n in nums:
            totalSum += n
            diff = totalSum - k

            result += prefixSums.get(diff, 0)
            prefixSums[totalSum] += 1

        return result
