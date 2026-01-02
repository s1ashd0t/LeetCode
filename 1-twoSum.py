class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        for index1, num in enumerate(nums):
            if target - num in nums[index1+1:]:
                return [index1,index1 + nums[index1+1:].index(target-num) + 1]