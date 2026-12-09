class SparseVector:
    def __init__(self, nums: List[int]):
        self.storage = {}

        for key, val in enumerate(nums):
            if val:
                self.storage[key] = val

    # Return the dotProduct of two sparse vectors
    def dotProduct(self, vec: 'SparseVector') -> int:
        result = 0

        a, b = self.storage, vec.storage

        if len(a) > len(b):
            a, b = b, a

        for key, val in a.items():
            if key in b:
                result += a[key] * b[key]
 
        return result

# Your SparseVector object will be instantiated and called as such:
# v1 = SparseVector(nums1)
# v2 = SparseVector(nums2)
# ans = v1.dotProduct(v2)