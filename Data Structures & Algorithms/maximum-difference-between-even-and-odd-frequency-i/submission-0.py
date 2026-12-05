class Solution:
    def maxDifference(self, s: str) -> int:
        index = Counter(s)
        odd, even = float('-inf'), float('inf')

        for num in index.values():
            if num % 2:
                odd = max(odd, num)
            else:
                even = min(even, num)
                
        return odd - even
