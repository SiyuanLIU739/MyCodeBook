class Solution:
    def minMoves(self, nums: list[int]) -> int:
        min_num = nums[0]

        for num in nums:
            if(num < min_num):
                min_num = num

        ans = 0
        for num in nums:
            ans += (num - min_num)

        return ans