class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        subset = []

        def DFS(openN: int, closeN: int) -> None:
            if openN == closeN == n:
                res.append(''.join(subset))
                return

            if openN < n:
                subset.append('(')
                DFS(openN + 1, closeN)
                subset.pop()

            if closeN < openN:
                subset.append(')')
                DFS(openN, closeN + 1)
                subset.pop()
        
        DFS(0, 0)
        return res
