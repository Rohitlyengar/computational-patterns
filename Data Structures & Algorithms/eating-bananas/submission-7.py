class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = max(piles)
        
        while l <= r:
            curr = 0
            mid = (l + r) // 2

            for pile in piles:
                curr += math.ceil(pile / mid)
            
            if curr <= h:
                res = min(res, mid)
                r = mid - 1
            else:
                l = mid + 1
        
        return res
