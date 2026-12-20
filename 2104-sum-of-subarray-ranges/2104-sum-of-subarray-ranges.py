class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        stack = []

        # Contribution of maximum elements
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] < nums[i]):
                j = stack.pop()
                k = stack[-1] if stack else -1
                ans += nums[j] * (j - k) * (i - j)

            stack.append(i)

        stack = []

        # Contribution of minimum elements
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] > nums[i]):
                j = stack.pop()
                k = stack[-1] if stack else -1
                ans -= nums[j] * (j - k) * (i - j)

            stack.append(i)

        return ans