import math


class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        i, j, k = math.inf, math.inf, math.inf

        for n in range(len(nums)):
            if nums[n] < i and nums[n] < j and nums[n] < k:
                i = nums[n]
            elif nums[n] > i and nums[n] < j and nums[n] < k:
                j = nums[n]
            elif nums[n] > i and nums[n] > j and nums[n] < k:
                k = nums[n]

        print((i, j, k))
        if i < j < k and (i != math.inf and j != math.inf and k != math.inf):
            return True
        else:
            return False
