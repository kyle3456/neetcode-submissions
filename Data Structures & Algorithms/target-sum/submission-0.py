class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        mem = {}
        def find(curr, am):
            if (curr, am) in mem:
                return mem[(curr, am)]
            if curr == len(nums):
                if am == target:
                    return 1
                return 0
            y = find(curr + 1, am + nums[curr])
            z = find(curr + 1, am - nums[curr])
            mem[(curr, am)] = y + z
            return y + z

        return find(0,0)

