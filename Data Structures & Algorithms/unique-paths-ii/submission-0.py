class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        prev_arr = [0 for _ in range(len(obstacleGrid[0]))]
        prev_arr[0] = 1
        
        for i in range(len(obstacleGrid)):
            prev = 0
            for j in range(len(obstacleGrid[0])):
                if obstacleGrid[i][j] == 1:
                    prev_arr[j] = 0
                    prev = 0
                    continue
                prev_arr[j] += prev
                prev = prev_arr[j]

        return prev
        

                