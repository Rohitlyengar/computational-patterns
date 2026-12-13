class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        if k == 0:
            return [0]
        
        if k == 1:
            return code[1:] + [code[0]]
        
        if k == -1:
            return [code[-1]] + code[:-1]
