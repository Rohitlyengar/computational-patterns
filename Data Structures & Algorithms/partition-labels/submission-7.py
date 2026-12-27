class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        index = {}

        for i, char in enumerate(s):
            index[char] = i
        
        start = end = 0

        res = []
        for i in range(len(s)):
            end = max(end, index[s[i]])

            if i == end:
                res.append(end - start + 1)
                start = i + 1
        
        return res

