class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        results = [intervals[0]]
        current = 0

        for i in range(1, len(intervals)):
            interval = intervals[i]

            if results[current][1] >= interval[0]:
                results[current][1] = max(interval[1], results[current][1])
                results[current][0] = min(interval[0], results[current][0])
            else:
                results.append(interval)
                current += 1

        return results