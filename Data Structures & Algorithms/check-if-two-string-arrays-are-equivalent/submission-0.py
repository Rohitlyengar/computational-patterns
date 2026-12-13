class Solution:
    def arrayStringsAreEqual(self, word1: List[str], word2: List[str]) -> bool:
        count1 = [0] * 26
        count2 = [0] * 26

        for s in word1:
            for c in s:
                count1[ord(c) - ord('a')] += 1

        for s in word2:
            for c in s:
                count2[ord(c) - ord('a')] += 1
        
        return count1 == count2
