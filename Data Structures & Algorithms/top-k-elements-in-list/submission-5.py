import heapq
from collections import defaultdict
from itertools import count

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = defaultdict(int)
        buckets = [[] for _ in range(len(nums) + 1)]
        result = []

        for n in nums:
            frequency[n] += 1

        for n, freq in frequency.items():
            buckets[freq].append(n)

        for bucket in reversed(buckets):
            for n in bucket:
                result.append(n)

                if len(result) == k:
                    return result
