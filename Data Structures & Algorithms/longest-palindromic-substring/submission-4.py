class Solution:
    def longestPalindrome(self, s: str) -> str:
        if len(s) == 1:
            return s
            
        longest = ''

        odd = ''
        even = ''

        i, j = 0, 1

        while j < len(s):
            even_tail, even_head = i, j
            odd_tail, odd_head = i - 1, j

            while even_tail >= 0 and even_head < len(s) and s[even_tail] == s[even_head]:
                even = s[even_tail] + even + s[even_head]
                even_tail, even_head = even_tail - 1, even_head + 1

            while odd_tail >= 0 and odd_head < len(s) and s[odd_tail] == s[odd_head]:
                if not odd:
                    odd = s[odd_head - 1]

                odd = s[odd_tail] + odd + s[odd_head]
                odd_tail, odd_head = odd_tail - 1, odd_head + 1

            if len(even) > len(longest):
                longest = even

            if len(odd) > len(longest):
                longest = odd

            if not longest:
                longest = s[j]

            even, odd = '', ''

            j += 1
            i = j - 1

        return longest
