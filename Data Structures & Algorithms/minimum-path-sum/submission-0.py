class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        prev_arr = [float("INF") for _ in range(len(grid[0]))]
        prev = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                prev_arr[j] = min(prev_arr[j], prev)
                prev_arr[j] += grid[i][j]
                prev = prev_arr[j] 
            if i + 1 == len(grid):
                return prev
            prev = float("INF")
        
        return prev