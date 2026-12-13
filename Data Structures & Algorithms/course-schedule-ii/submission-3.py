class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        preMap = defaultdict(list)

        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        
        visit, done = set(), set()
        def DFS(crs: int) -> bool:
            if crs in visit:
                return False
            
            if crs in done:
                return True
            
            visit.add(crs)

            for pre in preMap[crs]:
                if not DFS(pre):
                    return False
            
            visit.remove(crs)
            done.add(crs)

            return True
        
        for crs in range(numCourses):
            if not DFS(crs):
                return []
        
        return list(done)
