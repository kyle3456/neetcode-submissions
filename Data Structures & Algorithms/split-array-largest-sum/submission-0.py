class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        
        left = sum(nums) // k  
        right = sum(nums)           
        res = float("INF")
        m = max(nums)
        while left <= right:

            center = (left + right) // 2

            if center < max(nums):
                left = center + 1
                continue

            curr = 0
            r = 0
            for i in range(len(nums)):
                if curr + nums[i] > center:
                    r += 1
                    curr = 0
                curr += nums[i]

            if r + 1 > k:
                left = center + 1
            else:
                right = center - 1
                res = min(res, center)

        return res

