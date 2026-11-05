class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        ans = 0

        for i in arr1:
            distant = True

            for j in arr2:
                if(abs(i - j) <= d):
                    distant = False
                    break

            if(distant):
                ans += 1

        return ans