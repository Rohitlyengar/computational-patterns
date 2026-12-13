class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        inc = False
        dec = False

        if len(nums) == 1:
            return True

        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                dec = False
            elif nums[i] < nums[i - 1]:
                inc = False
                
        return inc or dec
