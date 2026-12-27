class Solution:
    def reverse(self, x: int) -> int:
        s = str(x).lstrip('-')[::-1]

        if len(s) == 10 and s > "2147483647":
            return 0
        
        return -int(s) if x < 0 else int(s)
        