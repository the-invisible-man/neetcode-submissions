class MovingAverage:

    def __init__(self, size: int):
        self.size = size
        self.stored = []
        self.i = 0

    def next(self, val: int) -> float:
        index = self.i % self.size

        if index <= len(self.stored) - 1:
            self.stored[index] = val
        else:
            self.stored.append(val)

        self.i += 1

        return sum(self.stored) / len(self.stored)

# Your MovingAverage object will be instantiated and called as such:
# obj = MovingAverage(size)
# param_1 = obj.next(val)
