class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        cache = {}

        def DFS(i: int, j: int) -> None:
            if i > j:
                return 0
            
            if i == j:
                return 1
            
            if (i, j) in cache:
                return cache[(i, j)]
            
            if s[i] == s[j]:
                cache[(i, j)] = DFS(i + 1, j - 1) + 2
            else:
                cache[(i, j)] = max(DFS(i + 1, j), DFS(i, j - 1))
            
            return cache[(i, j)]

        return DFS(0, len(s) - 1)
