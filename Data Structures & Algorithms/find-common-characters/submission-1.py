class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        index = Counter(words[0])

        for word in words:
            index = index & Counter(word)
        
        result = []
        for key, value in index.items():
            result.extend([key] * value)
        return result
