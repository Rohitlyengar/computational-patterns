class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        index = Counter(words[0])

        for word in words:
            index = index & Counter(word)
        
        return list(index.elements())
        