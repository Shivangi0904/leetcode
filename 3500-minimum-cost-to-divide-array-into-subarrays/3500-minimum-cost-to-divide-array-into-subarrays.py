from typing import List
from collections import deque

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        total = sum(cost)
        hull = deque([(0, 0)])
        s = c = dp = 0

        for a, b in zip(nums, cost):
            s += a
            c += b

            while len(hull) >= 2:
                m1, b1 = hull[0]
                m2, b2 = hull[1]

                if m2 * s + b2 <= m1 * s + b1:
                    hull.popleft()
                else:
                    break

            m, intercept = hull[0]
            dp = s * c + k * total + m * s + intercept

            m3, b3 = -c, dp - k * c

            while len(hull) >= 2:
                m1, b1 = hull[-2]
                m2, b2 = hull[-1]

                if (b2 - b1) * (m2 - m3) >= (b3 - b2) * (m1 - m2):
                    hull.pop()
                else:
                    break

            hull.append((m3, b3))

        return dp