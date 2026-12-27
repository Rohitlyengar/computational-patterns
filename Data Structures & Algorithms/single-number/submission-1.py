class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        xxor = nums[0]

        for num in nums[1:]:
            xxor ^= num
        
        return xxor
