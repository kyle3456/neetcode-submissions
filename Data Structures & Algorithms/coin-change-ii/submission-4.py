class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        res = 0
        mem = {}
        def find(curr, am):
            nonlocal res
            if am == amount:
                res += 1
                return 1
            elif am > amount:
                return 0
            else:
                if (curr, am) in mem:
                    res += mem[(curr, am)]
                    return mem[(curr, am)]
                if curr == len(coins):
                    return 0
                y = find(curr, coins[curr] + am)
                z = find(curr + 1, am)
                mem[(curr, am)] = y + z
            return y + z
        
        find(0, 0)
        return res
