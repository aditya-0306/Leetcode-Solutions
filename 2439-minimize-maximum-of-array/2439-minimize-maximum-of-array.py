class Solution:
    def minimizeArrayValue(self, nums: List[int]) -> int:
        prefix_sum = 0
        ans = 0
        
        for i, num in enumerate(nums):
            prefix_sum += num
            avg = (prefix_sum + i) // (i + 1)
            if avg > ans:
                ans = avg
                
        return ans

        