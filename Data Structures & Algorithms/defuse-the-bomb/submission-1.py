class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        if k == 0:
            return [0]
        
        if k > 0:
            return code[k:] + [code[0]]
        
        if k < 0:
            return [code[k]] + code[:k]
