
class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        total = sum(nums)
        left_sum = 0
        ans = float('inf')
        index = 0
        n = len(nums)

        for i in range(n):
            left_sum += nums[i]

            left_avg = left_sum // (i + 1)

            if i == n - 1:
                right_avg = 0
            else:
                right_avg = (total - left_sum) // (n - i - 1)

            diff = abs(left_avg - right_avg)

            if diff < ans:
                ans = diff
                index = i

        return index
