class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        heap = []

        index = Counter(arr)

        for key, value in index.items():
            heapq.heappush(heap, (value, key))
        
        while k > 0:
            if heap[0][0] <= k:
                k -= heap[0][0]
                heapq.heappop(heap)
            else:
                return len(heap)

        return len(heap)
