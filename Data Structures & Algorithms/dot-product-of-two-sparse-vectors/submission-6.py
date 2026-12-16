class SparseVector:
    def __init__(self, nums: List[int]):
        self.num_map = {}

        for i, n in enumerate(nums):
            if n != 0:
                self.num_map[i] = n

    # Return the dotProduct of two sparse vectors
    def dotProduct(self, vec: 'SparseVector') -> int:
        response = 0

        for i, n in vec.num_map.items():
            if i in self.num_map:
                response += self.num_map[i] * n

        return response


# Your SparseVector object will be instantiated and called as such:
# v1 = SparseVector(nums1)
# v2 = SparseVector(nums2)
# ans = v1.dotProduct(v2)
