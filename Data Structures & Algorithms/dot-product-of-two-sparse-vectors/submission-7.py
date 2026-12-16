class SparseVector:
    def __init__(self, nums: List[int]):
        self.num_map = {}

        for i, n in enumerate(nums):
            if n != 0:
                self.num_map[i] = n

    # Return the dotProduct of two sparse vectors
    def dotProduct(self, vec: 'SparseVector') -> int:
        a, b = self.num_map, vec.num_map
        response = 0

        if len(b) < len(a):
            a, b = b, a

        for i, n in a.items():
            if i in b:
                response += b[i] * n

        return response


# Your SparseVector object will be instantiated and called as such:
# v1 = SparseVector(nums1)
# v2 = SparseVector(nums2)
# ans = v1.dotProduct(v2)
