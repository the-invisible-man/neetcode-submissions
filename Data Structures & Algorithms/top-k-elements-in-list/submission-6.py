import heapq
from collections import defaultdict
from itertools import count

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = defaultdict(int)
        buckets = [[] for _ in range(len(nums) + 1)]
        result = []

        # Count how manys we see each number
        for n in nums:
            frequency[n] += 1

        # Because we know the max possible frequency is n
        # then we can exploit this to place them in a bucket
        # using total frequency of each as the key
        for n, freq in frequency.items():
            buckets[freq].append(n)

        # We want the most occurring elements so
        # we itereate ove the buckets in reverse
        for bucket in reversed(buckets):
            for n in bucket:
                result.append(n)

                # Check that we reached k for
                # every number added to our result
                if len(result) == k:
                    return result
