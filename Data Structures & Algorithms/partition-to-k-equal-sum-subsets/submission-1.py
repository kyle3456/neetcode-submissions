class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        if sum(nums) % k != 0:
            return False

        need = sum(nums) // k
        s = set()
        failed = set()
        def dfs(curr, amount):
            nonlocal failed
            nonlocal s
            if curr == need:
                amount += 1
                curr = 0
            if amount == k:
                return True
            t = frozenset(s)
            if t in failed:
                return False
            for i in range(len(nums)):
                if curr + nums[i] > need or i in s:
                    continue
                s.add(i)
                if dfs(curr + nums[i], amount):
                    return True
                s.remove(i)
            failed.add(t)
            return False
        
        return dfs(0, 0)
        
