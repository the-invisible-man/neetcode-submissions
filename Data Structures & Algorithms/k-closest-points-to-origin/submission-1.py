from math import sqrt
import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        heap = []
        mapping = collections.defaultdict(list)
        res = []

        for i, point in enumerate(points):
            x, y = point

            distance = sqrt(
                pow(x - 0, 2) + pow(y - 0, 2)
            )

            mapping[distance].append(point)

            if len(heap) < k:
                heapq.heappush(heap, -distance)
            elif distance < -heap[0]:
                removed = heapq.heapreplace(heap, -distance) * -1
                if removed in mapping:
                    del mapping[removed]

        for distance in heap:
            distance *= -1
            if distance in mapping:
                res += mapping[distance]
                del mapping[distance]

        return res

            