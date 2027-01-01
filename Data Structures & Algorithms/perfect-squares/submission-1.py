class Solution:
    def numSquares(self, n: int) -> int:
        memo = {}
        def find(curr, amount, s):
            if (curr, s) in memo:
                return memo[(curr, s)]

            if curr > math.sqrt(n):
                return float('INF')
            if s > n:
                return float('INF')
            if s == n:
                return 0

            x = find(curr + 1, amount, s)
            y = 1 + find(curr, amount + 1, s + curr * curr)

            memo[(curr, s)] = min(x, y)
            return min(x, y)
            

        return find(1,0,0)

            
