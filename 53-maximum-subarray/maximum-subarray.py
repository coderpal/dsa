class Solution:
    def maxSubArray(self, nums: list[int]) -> int:

        # initialize 2-variables
        # current_sum and max_sum starting from index 0
        current_sum = nums[0]
        max_sum = nums[0]


        # traverse through the list starting from index 1
        for num in nums[1:]:

            # find max from current sum and extend it by one element
            current_sum = max(num, current_sum + num)

            # find max from current sum and already max
            max_sum = max(max_sum, current_sum)

        # return max sum
        return max_sum