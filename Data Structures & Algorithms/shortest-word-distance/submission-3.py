class Solution:
    def shortestDistance(self, wordsDict: List[str], word1: str, word2: str) -> int:
        index = defaultdict(list)
        for i, word in enumerate(wordsDict):
            index[word].append(i)
        
        first = index[word1]
        second = index[word2]

        i = j = 0
        res = float('inf')
        while i < len(first) and j < len(second):
            res = min(res, abs(first[i] - second[j]))
            if first[i] < second[j]:
                i += 1
            else:
                j += 1
        
        return res
