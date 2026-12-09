class SparseVector:
    def __init__(self, nums: List[int]):
        self.storage = {}

        for key, val in enumerate(nums):
            if val:
                self.storage[key] = val

    # Return the dotProduct of two sparse vectors
    def dotProduct(self, vec: 'SparseVector') -> int:
        result = 0

        if len(self.storage) != len(vec.storage):
            a = min(self.storage, vec.storage, key=len)
            b = max(self.storage, vec.storage, key=len)
        else:
            a = self.storage
            b = vec.storage

        for key, val in a.items():
            if key in b:
                result += a[key] * b[key]
 
        return result

# Your SparseVector object will be instantiated and called as such:
# v1 = SparseVector(nums1)
# v2 = SparseVector(nums2)
# ans = v1.dotProduct(v2)

# 
# [1,  , 4, 5, 6,  ,  ]
# [3, 4,  ,  , 3, 3, 6]

# [1, 4, 5, 6]
# []