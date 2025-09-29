class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left, max_seq, zero_count = 0, 0, 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zero_count += 1
            while zero_count > k:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1

            max_seq = max(max_seq, right - left + 1)

        return max_seq
