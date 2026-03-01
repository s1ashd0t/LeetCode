class Solution(object):
    def fourSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        nums.sort()
        return self.kSum(nums, target, 4, 0)

    def kSum(self, nums, target, k, start):
        result = []
        n = len(nums)

        # No numbers left to choose, or remaining range can't possibly reach target
        if start == n:
            return result
        avg = target / float(k)
        if nums[start] > avg or avg > nums[-1]:
            return result

        if k == 2:
            return self.twoSum(nums, target, start)

        for i in range(start, n):
            # Skip duplicate values to avoid duplicate quadruplets
            if i > start and nums[i] == nums[i - 1]:
                continue

            for subset in self.kSum(nums, target - nums[i], k - 1, i + 1):
                result.append([nums[i]] + subset)

        return result

    def twoSum(self, nums, target, start):
        result = []
        lo, hi = start, len(nums) - 1

        while lo < hi:
            total = nums[lo] + nums[hi]
            if total < target:
                lo += 1
            elif total > target:
                hi -= 1
            else:
                result.append([nums[lo], nums[hi]])
                lo += 1
                hi -= 1
                while lo < hi and nums[lo] == nums[lo - 1]:
                    lo += 1
                while lo < hi and nums[hi] == nums[hi + 1]:
                    hi -= 1

        return result