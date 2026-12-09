from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        fresh=0
        queue=deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    fresh+=1
                elif grid[i][j]==2:
                    queue.append((i,j))
        directions=[(1,0),(0,1),(-1,0),(0,-1)]
        time=0
        while queue and fresh:
            for _ in range(len(queue)):
                r,c=queue.popleft()
                for i,j in directions:
                    di=i+r
                    dj=j+c
                    if di in range(len(grid)) and dj in range(len(grid[0])) and grid[di][dj]==1:
                        fresh-=1
                        queue.append((di,dj))
                        grid[di][dj]=2
            time+=1
        return time if fresh==0 else -1


        