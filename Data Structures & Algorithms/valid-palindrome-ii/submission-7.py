class Solution:
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        skips = 0
        res = True

        while l < r:
            if s[l] != s[r]:
                skips += 1

                l += 1

                if skips > 1:
                    res = False
                    break
                
                continue

            l += 1
            r -= 1

        skips = 0
        l, r = 0, len(s) - 1

        while l < r and res is False:
            if s[l] != s[r]:
                skips += 1

                r -= 1

                if skips > 1:
                    return False
                
                continue

            l += 1
            r -= 1

        return True
