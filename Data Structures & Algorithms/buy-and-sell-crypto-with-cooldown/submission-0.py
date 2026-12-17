class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = defaultdict(int)
        def dfs(curr, buying):
            if curr >= len(prices):
                return 0
            if (curr, buying) in dp:
                return dp[(curr, buying)]
            if buying:
                buy = dfs(curr + 1, False) - prices[curr]
                cooldown = dfs(curr + 1, buying)
                dp[(curr, buying)] = max(buy, cooldown)
            else:
                sell = dfs(curr + 2, True) + prices[curr]
                cooldown = dfs(curr + 1, buying)
                dp[(curr, buying)] = max(sell, cooldown)

            return dp[(curr, buying)]

        return dfs(0, True)            
