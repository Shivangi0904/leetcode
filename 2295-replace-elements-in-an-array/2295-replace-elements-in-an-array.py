
class Solution:
    def arrayChange(self, nums, operations):
        pos = {}

        for i in range(len(nums)):
            pos[nums[i]] = i

        for a, b in operations:
            idx = pos[a]
            nums[idx] = b

            pos[b] = idx
            del pos[a]

        return nums
