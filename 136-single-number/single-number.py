class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        
        # This can be solved with frequency map, but it uses O(n)
        # it is explicitly stated, that we need linear time
        # we will use XOR (^=)
        # XOR cancels out pairs, and only single or unpaired item remains

        # initialize result as 0
        result = 0

        # traverse, and use XOR operator
        for num in nums:
            result ^= num   #same as result = result^num

        return result
       