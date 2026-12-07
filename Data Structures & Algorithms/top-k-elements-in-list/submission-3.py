import heapq
from collections import defaultdict
from itertools import count

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = []
        frequency = defaultdict(int)

        for n in nums:
            frequency[n] += 1

        for n, freq in frequency.items():
            if len(heap) < k:
                heapq.heappush(heap, (freq, n))
            elif freq > heap[0][0]:
                heapq.heapreplace(heap, (freq, n))

        return [n for _, n in heap]
