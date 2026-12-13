class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        largest = secondLargest = smallest = secondSmallest = nums[0]

        for i in range(1, len(nums)):
            if nums[i] > largest:
                secondLargest = largest
                largest = nums[i]
            elif nums[i] > secondLargest and nums[i] < largest:
                secondLargest = nums[i]
            elif nums[i] < smallest:
                secondSmallest = smallest
                smallest = nums[i]
            elif nums[i] < secondSmallest and nums[i] > smallest:
                secondSmallest = nums[i]
        
        return (largest * secondLargest) - (smallest * secondSmallest)
        