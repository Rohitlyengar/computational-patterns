class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        res = -1

        for i in range(len(s)):
            if s.rindex(s[i]) != s.index(s[i]):
                res = max(res, s.rindex(s[i]) - s.index(s[i]) - 1)
        
        return res
