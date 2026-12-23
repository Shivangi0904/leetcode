class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        total = curr = 0

        for i, ch in enumerate(s):
            c = ord(ch) - ord('a')
            curr += i - last[c]
            total += curr
            last[c] = i

        return total