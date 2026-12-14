from collections import defaultdict

class Solution:
    def customSortString(self, order: str, s: str) -> str:
        ranking = defaultdict(lambda: len(order))

        for i, c in enumerate(order):
            ranking[c] = i

        return "".join(sorted(s, key=lambda c: ranking[c]))
