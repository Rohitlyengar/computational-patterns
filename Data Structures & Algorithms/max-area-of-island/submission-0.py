class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0
        ROWS, COLS = len(grid), len(grid[0])

        def DFS(r: int, c: int, curr: int) -> None:
            nonlocal res
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == 0 or grid[r][c] == '#':
                return
            
            curr += int(grid[r][c])
            res = max(res, curr)

            grid[r][c] = '#'

            DFS(r + 1, c, curr)
            DFS(r - 1, c, curr)
            DFS(r, c + 1, curr)
            DFS(r, c - 1, curr)

            grid[r][c] = 1 
        
        for r in range(ROWS):
            for c in range(COLS):
                DFS(r, c, 0)
        
        return res
        
