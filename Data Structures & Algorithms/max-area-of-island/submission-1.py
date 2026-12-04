class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0
        curr = 0
        ROWS, COLS = len(grid), len(grid[0])

        def DFS(r: int, c: int) -> None:
            nonlocal res, curr
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == 0 or grid[r][c] == '#':
                return
            
            curr += grid[r][c]
            res = max(res, curr)

            grid[r][c] = '#'

            DFS(r + 1, c)
            DFS(r - 1, c)
            DFS(r, c + 1)
            DFS(r, c - 1)
        
        for r in range(ROWS):
            for c in range(COLS):
                curr = 0
                DFS(r, c)
        
        return res
        