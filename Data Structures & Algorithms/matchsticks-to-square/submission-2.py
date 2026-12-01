class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:

        if len(matchsticks) == 0 or sum(matchsticks) % 4 != 0:
            return False
        length = sum(matchsticks) // 4
        if max(matchsticks) > length:
            return False
        seen = set()
        failed = set()
        def dfs(curr, amount):
            nonlocal seen
            nonlocal failed
            if curr == length:
                amount += 1
                curr = 0
            if amount == 4:
                return True
            s = frozenset(seen)
            if s in failed:
                return False

            for i in range(len(matchsticks)):
                if i in seen or matchsticks[i] + curr > length:
                    continue

                seen.add(i)
                if dfs(curr + matchsticks[i], amount):
                    return True
                seen.remove(i)

            failed.add(s)
            return False   
        
        return dfs(0, 0)