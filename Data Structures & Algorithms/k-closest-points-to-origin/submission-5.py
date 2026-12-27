class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        res = []
        heap = []

        for x, y in points:
            heapq.heappush(heap, [math.sqrt(x ** 2 + y ** 2), x, y])
        
        for _ in range(k):
            dist, x, y = heapq.heappop(heap)
            res.append([x, y])
        
        return res
