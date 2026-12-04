class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        visit = set()
        ROWS, COLS = len(grid), len(grid[0])

        def addCell(r: int, c: int) -> None:
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or (r, c) in visit or grid[r][c] != 1:
                return

            visit.add((r, c))
            q.append([r, c])

        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append([r, c])
                    visit.add((r, c))
        
        res = 0
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                grid[r][c] = 2

                addCell(r + 1, c)
                addCell(r - 1, c)
                addCell(r, c + 1)
                addCell(r, c - 1)

            res += 1
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1
                    
        return max(0, res - 1)
