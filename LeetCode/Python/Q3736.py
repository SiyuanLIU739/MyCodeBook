class Solution:
    def minMoves(self, nums: List[int]) -> int:
        max_num = nums[0]

        for num in nums:
            if(num > max_num):
                max_num = num

        ans = 0
        for num in nums:
            ans += (max_num - num)

        return ans