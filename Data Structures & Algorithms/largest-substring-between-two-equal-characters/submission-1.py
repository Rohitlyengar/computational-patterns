class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        res = -1
        firstIndex = {}
        lastIndex = {}

        for i, c in enumerate(s):
            if c not in firstIndex:
                firstIndex[c] = i
            else:
                lastIndex[c] = i

        for c in lastIndex:
                res = max(res, lastIndex[c] - firstIndex[c] - 1)
        return res
