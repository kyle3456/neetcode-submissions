class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        mem = {}
        def find(i, j):
            if (i, j) in mem:
                return mem[(i, j)]
            x = 0
            if i + 1 != len(matrix) and matrix[i + 1][j] > matrix[i][j]:
                x = find(i + 1, j)
            y = 0
            if i - 1 != -1 and matrix[i - 1][j] > matrix[i][j]:
                y = find(i - 1, j)
            z = 0
            if j + 1 != len(matrix[0]) and matrix[i][j + 1] > matrix[i][j]:
                z = find(i, j + 1)
            zz = 0
            if j - 1 != -1 and matrix[i][j - 1] > matrix[i][j]:
                zz = find(i, j - 1)

            mem[(i, j)] = 1 + max(x, y, z, zz)
            return 1 + max(x, y, z, zz)
            
        res = 0
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                res = max(find(i, j), res)
        return res