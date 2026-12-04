class Solution:
    def checkMove(self, board: List[List[str]], rMove: int, cMove: int, color: str) -> bool:
        directions = [
            (0, 1), (1, 0), (0, -1), (-1, 0),
            (1, 1), (-1, 1), (1, -1), (-1, -1)
        ]

        opponent = 'W' if color == 'B' else 'B'

        for dr, dc in directions:
            opp = 0
            r, c = rMove + dr, cMove + dc

            while r >= 0 and c >= 0 and r < 8 and c < 8 and board[r][c] == opponent:
                opp += 1
                r += dr
                c += dc
            
            if r >= 0 and c >= 0 and r < 8 and c < 8 and opp >= 1 and board[r][c] == color:
                return True
        
        return False
            