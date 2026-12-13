class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        largest, secondLargest = float('-inf'), float('-inf')
        smallest, secondSmallest  = float('inf'), float('inf')

        for i in range(len(nums)):
            if nums[i] > largest:
                secondLargest = largest
                largest = nums[i]
            elif nums[i] > secondLargest and nums[i] < largest:
                secondLargest = nums[i]
            
            if nums[i] < smallest:
                secondSmallest = smallest
                smallest = nums[i]
            elif nums[i] < secondSmallest and nums[i] > smallest:
                secondSmallest = nums[i]
        
        return (largest * secondLargest) - (smallest * secondSmallest)
        