class Solution(object):
    def threeSumClosest(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        nums.sort()
        n = len(nums)
        closest_sum = nums[0] + nums[1] + nums[2]

        for i in range(n - 2):
            # Skip duplicate starting values, no correctness gain but avoids redundant work
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, n - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if abs(total - target) < abs(closest_sum - target):
                    closest_sum = total

                if total == target:
                    return total  # can't get closer than exact
                elif total < target:
                    left += 1
                else:
                    right -= 1

        return closest_sum