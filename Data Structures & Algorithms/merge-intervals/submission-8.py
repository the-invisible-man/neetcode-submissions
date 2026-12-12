class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        result = [intervals[0]]

        for i in range(1, len(intervals)):
            interval = intervals[i]
            prev = len(result) - 1

            if result[prev][1] >= interval[0]:
                result[prev][1] = max(interval[1], result[prev][1])
            else:
                result.append(interval)

        return result
