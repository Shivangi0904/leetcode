from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @cache
        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0

            if i < n and s1[i].isdigit():
                num = 0
                k = i

                while k < n and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    k += 1

                    if dfs(k, j, diff + num):
                        return True

            if j < m and s2[j].isdigit():
                num = 0
                k = j

                while k < m and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    k += 1

                    if dfs(i, k, diff - num):
                        return True

            if diff > 0:
                if j < m and s2[j].isalpha():
                    return dfs(i, j + 1, diff - 1)

            elif diff < 0:
                if i < n and s1[i].isalpha():
                    return dfs(i + 1, j, diff + 1)

            else:
                if i < n and j < m:
                    if s1[i].isalpha() and s1[i] == s2[j]:
                        return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)