class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        # initiat empty dictionary
        # hash map
        seen = {}

        # iterate over all the elements, with index in nums
        for i, n in enumerate(nums):

            # we must find complementary for Optimal Solution
            # unlike actually iterating one by one in brute Force solution.
            complement = target - n

            # if we have complement in seen, add it
            if complement in seen:
                return [seen[complement], i]    # seen[complement] gives index of complement
                                                # i gives index of the already present value

            # if complement not in seen, add it in seen hashmap for consequent iteration
            seen[n] = i

        # return the list
        return []