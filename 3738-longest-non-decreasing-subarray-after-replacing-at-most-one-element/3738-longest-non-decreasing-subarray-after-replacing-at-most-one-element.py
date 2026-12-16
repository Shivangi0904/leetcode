class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1
        prev = normal = modified = 1

        for i in range(1, n):
            curr = normal + 1 if nums[i] >= nums[i - 1] else 1

            best = 2

            if nums[i] >= nums[i - 1]:
                best = modified + 1

            if i >= 2 and nums[i] >= nums[i - 2]:
                best = max(best, prev + 2)

            ans = max(ans, best, normal + 1, curr)

            prev = normal
            normal = curr
            modified = best

        return ans