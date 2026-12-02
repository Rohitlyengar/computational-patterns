class Solution:
    def minOperations(self, s: str) -> int:
        zero = 0
        for i in range(len(s)):
            if i % 2 == 0 and s[i] != '0':
                zero += 1
            elif i % 2 == 1 and s[i] != '1':
                zero += 1

        one = 0
        for i in range(len(s)):
            if i % 2 == 0 and s[i] != '1':
                one += 1
            elif i % 2 == 1 and s[i] != '0':
                one += 1
        
        return min(zero, one)
        