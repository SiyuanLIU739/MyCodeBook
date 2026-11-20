
class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        nums.sort()

        l = 0
        r = len(nums) - 1
        
        return min(nums[r] - nums[l + 2], nums[r - 2] - nums[l], nums[r - 1] - nums[l + 1])