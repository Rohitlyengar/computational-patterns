class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        h = len(matrix) - 1

        while l <= h:
            mid = (l + h) // 2
            
            if matrix[mid][0] == target:
                return True
            elif matrix[mid][0] > target:
                h = mid - 1
            else:
                l = mid + 1
        
        l = 0
        r = len(matrix[0]) - 1

        while l <= r:
            mid = (l + r) // 2

            if matrix[h][mid] == target:
                return True
            elif matrix[h][mid] > target:
                r = mid - 1
            else:
                l = mid + 1
                
        return False
