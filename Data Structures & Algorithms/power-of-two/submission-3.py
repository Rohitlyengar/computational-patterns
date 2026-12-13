class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n <= 0:
            return False

        l = 0
        r = 31
        while l <= r:
            mid = (l + r) // 2

            if 2 ** mid == n:
                return True
            if 2 ** mid > n:
                r = mid - 1
            else:
                l = mid + 1

        return False
