class Solution:
    def maximumSwap(self, num: int) -> int:
        digits = list(str(num))
        max_digit = "0"
        max_i = swap_i = swap_j = -1

        for i in reversed(range(len(digits))):
            if digits[i] > max_digit:
                max_digit = digits[i]
                max_i = i

            if digits[i] < max_digit:
                swap_i, swap_j = i, max_i
            
        digits[swap_i], digits[swap_j] = digits[swap_j], digits[swap_i]

        return int(''.join(digits))
