class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        s1, s2 = set(nums1), set(nums2)
        l1 = [item for item in s1 if item not in s2]
        l2 = [item for item in s2 if item not in s1]
        return [l1, l2]
