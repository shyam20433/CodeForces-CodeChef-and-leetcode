class Solution(object):
    def uniquePathsWithObstacles(self, grid):
        """
        :type obstacleGrid: List[List[int]]
        :rtype: int
        """
        if grid[0][0]:
            grid[0][0]=0
        else:
            grid[0][0]=1
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if i==j==0:
                    continue
                if grid[i][j]:
                    grid[i][j]=0
                elif i>0 and j>0:
                    grid[i][j]=grid[i-1][j]+grid[i][j-1]
                elif i>0:
                    grid[i][j]=grid[i-1][j]
                elif j>0:
                    grid[i][j]=grid[i][j-1]
        return grid[-1][-1]