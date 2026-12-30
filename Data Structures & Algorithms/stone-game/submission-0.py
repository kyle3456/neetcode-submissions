class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        s = {}
        def find(count, left, right, turn):
            if left == right:
                return 0
            if (count, left, right) in s:
                return s[(count, left, right)]
            x = find(count, left + 1, right, not turn)
            y = find(count, left, right - 1, not turn)
            if turn:
                s[(count, left, right)] = count + max(x, y)
                return count + max(x, y)
            s[(count, left, right)] = count - max(x, y)
            return count - max(x, y)

        x = find(0, 0, len(piles) - 1, True)
        if x < 0:
            return False
        return True