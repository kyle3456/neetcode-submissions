class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        memo = {}
        def find(curr, M, turn, alice):
            if curr >= len(piles):
                return (0, 0)
            if (curr, M, turn) in memo:
                return memo[(curr, M, turn)]
            if turn:
                total = float("-INF")
            else:
                total = float("INF")
            used_s = 0
            s = 0
            for i in range(curr, curr + 2 * M):
                if i >= len(piles):
                    break
                s += piles[i]
                z = find(i + 1, max(M, i - curr + 1), not turn, alice)
                x = z[0]

                if turn:
                    x += s
                    if x > total:
                        used_s = s + z[1]
                    total = max(x, total)

                else:
                    x -= s
                    if x < total:
                        used_s = z[1]
                    total = min(x, total)
            if turn:
                alice += used_s
            else:
                alice = used_s

            memo[(curr, M, turn)] = (total, alice)
            return (total, alice)

        x = find(0, 1, True, 0)
        return x[1]
            
