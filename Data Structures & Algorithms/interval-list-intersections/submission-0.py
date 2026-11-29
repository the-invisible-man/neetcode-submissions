class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        res = []
        first, second = 0, 0

        while first < len(firstList) and second < len(secondList):
            if firstList[first][0] > secondList[second][1]:
                second += 1
                continue

            if secondList[second][0] > firstList[first][1]:
                first += 1
                continue

            start = max(firstList[first][0], secondList[second][0])
            end = min(firstList[first][1], secondList[second][1])

            res.append([start, end])

            if firstList[first][1] == secondList[second][1]:
                first += 1
                second +=1
            elif secondList[second][1] > firstList[first][1]:
                first += 1
            else:
                second += 1

        return res