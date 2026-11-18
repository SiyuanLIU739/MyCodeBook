class Solution:
    def minChanges(self, s: str) -> int:
        nums = []

        num = 0
        for i in range(len(s)):
            if(i == 0 or s[i] == s[i - 1]):
                num += 1
            else:
                nums.append(num)
                num = 1

        nums.append(num)

        ans = 0
        for i in range(len(nums)):
            if(nums[i] % 2 == 1):
                ans += 1
                nums[i + 1] -= 1

        return ans