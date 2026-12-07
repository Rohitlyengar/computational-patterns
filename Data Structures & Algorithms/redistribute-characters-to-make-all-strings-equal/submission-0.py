class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        index = {}

        for word in words:
            for c in word:
                index[c] = 1 + index.get(c, 0)
        
        for key, value in index.items():
            if value % len(words):
                return False
        return True
