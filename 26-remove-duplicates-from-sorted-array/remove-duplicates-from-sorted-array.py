class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        

        # edge case first
        # there cannot be unique or duplicate elements in an empty list
        if not nums:
            return 0

        # initialize left and right pointers
        left = 0
        right = 1

        # right traverses till the end of the list
        # note that, it will start from 1, and not 0, as first element is always unique
        for right in range(1, len(nums)):

            # if both left and right indexes are not equal, means a unique is found
            # if unique is found, increase left by 1 poisiton
            if nums[left] != nums[right]:
                left += 1

                # now if duplicates encountered
                nums[left] = nums[right]

        # return left + 1
        return left+1