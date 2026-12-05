class Solution:
    def numSubseq(self, nums: List[int], target: int) -> int:
        l = res = 0
        r = len(nums) - 1
        MOD = 10 ** 9 + 7
        nums.sort()

        while l <= r:
            if nums[l] + nums[r] > target:
                r -= 1
            else:
                res += pow(2, r - l)
                l += 1
        return res % MOD
            