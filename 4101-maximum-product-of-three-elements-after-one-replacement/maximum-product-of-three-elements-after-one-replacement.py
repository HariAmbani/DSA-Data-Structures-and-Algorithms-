class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        len_nums = len(nums)
        max_one = 0
        max_two = 0

        for i in range(len_nums):
            if abs(nums[i]) > max_one:
                max_two = max_one
                max_one = abs(nums[i])
            elif abs(nums[i]) > max_two:
                max_two = abs(nums[i])
        
        print(max_one)
        print(max_two)
        
        if max_one == 0 or max_two == 0:
            return 0
        else:
            return max_one * max_two * 100000
        