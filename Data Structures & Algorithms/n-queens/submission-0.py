class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        cols, diag, anti = set(), set(), set()
        board = [["."] * n for _ in range(n)]
        res = []
        
        def search(curr):
            if curr == n:
                res.append(["".join(row) for row in board])
                return
            for i in range(n):
                    if i in cols or (curr - i) in diag or (curr + i) in anti:
                        continue
                    cols.add(i)
                    diag.add(curr - i)
                    anti.add(curr + i)
                    board[curr][i] = "Q"
                    search(curr + 1)
                    board[curr][i] = "."
                    cols.remove(i)
                    diag.remove(curr - i)
                    anti.remove(curr + i)
            return

        search(0)
        return res



