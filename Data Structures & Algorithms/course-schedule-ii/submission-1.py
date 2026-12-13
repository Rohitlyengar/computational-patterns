class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        preMap = defaultdict(list)

        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        visit = set()
        def DFS(crs: int) -> None:
            if crs in visit:
                return False
            
            if preMap[crs] == []:
                res.append(crs)
                return True
            
            visit.add(crs)

            for pre in preMap[crs]:
                if not DFS(pre):
                    return False
            visit.remove(crs)
            preMap[crs] = []

            res.append(crs)
            return True
        
        for crs in range(numCourses):
            if not DFS(crs):
                return []
        
        return res
