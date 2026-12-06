class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        index = Counter(words[0])

        for word in words:
            cur = Counter(word)
            for key, value in index.items():
                index[key] = min(value, cur[key])
        
        result = []
        for key, value in index.items():
            result.extend([key] * value)
        return result
