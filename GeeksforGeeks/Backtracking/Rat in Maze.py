
class Solution:

    def ratInMaze(self, grid: list[list[int]]) -> list[str]:
        # code here
        if grid[-1][-1]!=1 or grid[0][0]!=1:
            return []

        res=[]
        sol=[]
        
        directions=[(1,0,"D"),(0,1,"R"),(-1,0,"U"),(0,-1,"L")]

        def backtracking(i,j):
            if i==len(grid)-1 and j==len(grid[0])-1:
                res.append("".join(sol))
                return 
            if i>len(grid)-1 or j>len(grid[0])-1:
                return
            grid[i][j]=0

            for r,c,path in directions:
                di=i+r
                dj=j+c
                if di in range(len(grid)) and dj in range(len(grid)) and grid[di][dj]==1:
                    sol.append(path)
                    backtracking(di,dj)
                    sol.pop()
            grid[i][j]=1
        
        backtracking(0,0)
        return sorted(res)