class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        s = {}
        count = 0
        def find(left, right, turn):
            nonlocal count
            if left == right:
                if turn:
                    return piles[left]
                return -piles[left]
            if (left, right) in s:
                return s[(left, right)]
            if turn:
                x = find(left + 1, right, not turn) + piles[left]
                y = find(left, right - 1, not turn) + piles[right]
            else:
                x = find(left + 1, right, not turn) - piles[left]
                y = find(left, right - 1, not turn) - piles[right]

            if turn:
                count += max(x,y)
                s[(left, right)] = max(x, y)
                return max(x,y)
            count += min(x,y)
            s[(left, right)] = min(x, y)
            return min(x,y)
            

        x = find(0, len(piles) - 1, True)
        if x < 0:
            return False
        return True