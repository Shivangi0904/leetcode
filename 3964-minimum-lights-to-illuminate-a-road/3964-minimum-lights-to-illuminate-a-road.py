class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        ans = curr = 0
        covered = -1

        for i in range(n):
            curr += diff[i]

            if curr == 0 and i > covered:
                ans += 1
                covered = i + 2

        return ans