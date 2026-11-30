class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = [intervals[0]]
        ptr = 0

        for current in intervals:
            if res[ptr][1] >= current[0] or current[0] <= res[ptr][0]:
                res[ptr][1] = max(current[1], res[ptr][1])
                res[ptr][0] = min(current[0], res[ptr][0])
            else:
                res.append(current)
                ptr += 1

        return res