class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            return sum(i * s for i, s in enumerate(sorted(score), 1))

        pre = [0] * n

        for u, v in edges:
            pre[v] |= 1 << u

        full = (1 << n) - 1
        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(full):
            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1
            remaining = full ^ mask
            curr = dp[mask]

            while remaining:
                bit = remaining & -remaining
                remaining ^= bit
                i = bit.bit_length() - 1

                if mask & pre[i] == pre[i]:
                    nxt = mask | bit
                    val = curr + score[i] * pos

                    if val > dp[nxt]:
                        dp[nxt] = val

        return dp[full]