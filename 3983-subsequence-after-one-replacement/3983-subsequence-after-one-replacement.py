class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        a = b = 0

        for c in t:
            prev = a

            if a < n and s[a] == c:
                a += 1

            if b < n and s[b] == c:
                b += 1

            b = max(b, min(prev + 1, n))

            if b == n:
                return True

        return b == n