class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:

        # there would be two loops, both for loops.
        # the first loop will just see the first window, and save it as a result.
        # first loop is window
        current = 0     # current holds the running total

        for i in range(k):      # we are onl condsidering first window, from 1 to k (range, k excluded)
            current += nums[i]      # we are adding all the k's

        result = current       # we are initializing result variable, current sum is the initial value

        # second loop that actually slides
        for i in range(k, len(nums)):

            current = current + nums[i] - nums[i - k]   # adds current iteration. removes value k steps before
            result = max(result, current)   # checks which is maximum window

        return result/k     # returns average

        