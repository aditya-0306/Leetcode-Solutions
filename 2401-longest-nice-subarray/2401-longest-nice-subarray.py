
class Solution:
    def longestNiceSubarray(self, nums: List[int]) -> int:
        left = 0
        mask = 0
        best = 0
        
        for right, num in enumerate(nums):
            while (mask & num) != 0:
                mask ^= nums[left]
                left += 1
            mask |= num
            best = max(best, right - left + 1)
            
        return best
        