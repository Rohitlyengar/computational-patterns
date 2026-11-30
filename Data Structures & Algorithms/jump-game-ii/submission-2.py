class Solution:
    def jump(self, nums: List[int]) -> int:
        res = 0
        l = r = 0

        while r < len(nums) - 1:
            maximum = 0
            for i in range(l, r + 1):
                maximum = max(maximum, nums[i] + i)
            l = r + 1
            r = maximum
            res += 1
        return res

        