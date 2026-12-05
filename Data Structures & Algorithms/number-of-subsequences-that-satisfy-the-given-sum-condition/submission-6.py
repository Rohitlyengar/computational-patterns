class Solution:
    def numSubseq(self, nums: List[int], target: int) -> int:
        res = 0
        l = 0
        r = len(nums) - 1
        nums.sort()

        while l <= r:
            if nums[l] + nums[r] > target:
                r -= 1
            else:
                res += pow(2, r - l)
                l += 1
        return res % (10 ** 9 + 7)
  