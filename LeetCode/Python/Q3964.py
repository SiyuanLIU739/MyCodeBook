class Solution:
    def minLights(self, lights: list[int]) -> int:
        ranges = []

        end = len(lights) - 1

        for i in range(len(lights)):
            if(lights[i] == 0):
                continue

            ranges.append([max(0, i - lights[i]), min(end, i + lights[i])])

        ranges.sort()

        current = -1
        ans = 0
        for r in ranges:
            if(r[0] > current + 1):
                diff = r[0] - current - 1
                ans += diff // 3
                if(diff % 3 > 0):
                    ans += 1

            current = max(r[1], current)

        if(current != end):
            diff = end - current
            ans += diff // 3
            if(diff % 3 != 0):
                ans += 1

        return ans