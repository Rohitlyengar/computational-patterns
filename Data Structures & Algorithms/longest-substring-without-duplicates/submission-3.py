class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = l = 0
        index = set()

        for r in range(len(s)):
            while s[r] in index:
                index.remove(s[l])
                l += 1
            
            index.add(s[r])
            res = max(res, r - l + 1)
        
        return res
