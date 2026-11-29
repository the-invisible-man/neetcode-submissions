class Solution:
    def longestPalindrome(self, s: str) -> str:
        longest = (0, 1)

        def expand(left, right):
            nonlocal longest

            while left >= 0 and right < len(s) and s[left] == s[right]:
                left, right = left - 1, right + 1

            if right - left - 1 > longest[1] - longest[0]:
                longest = (left + 1, right)

        for i in range(len(s)):
            expand(i, i)       # Odd palindrome
            expand(i, i + 1)   # Even palindrome

        return s[longest[0]:longest[1]]
