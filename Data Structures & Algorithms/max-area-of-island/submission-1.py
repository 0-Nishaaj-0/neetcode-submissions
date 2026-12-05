class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        #using stack

        stack = []
        seen = set()

        ROWS = len(grid)
        COLS = len(grid[0])

        seen = set()

        directions= [(1,0),(-1,0),(0,1), (0,-1)]
        maxArea = 0
        area = 0
        for row in range(ROWS):
            for col in range(COLS): #start dfs on a cell if its a 1
                if (grid[row][col] == 1 and (row,col) not in seen):
                    seen.add((row,col))
                    stack.append((row,col))
                    area = 0
                    while stack:
                        currRow, currCol = stack.pop()
                        area+=1
                        for dr,dc in directions:
                            nr = currRow + dr
                            nc = currCol + dc

                            if (0<=nr<ROWS and 0<=nc<COLS and (nr,nc) not in seen and grid[nr][nc] == 1):
                                seen.add((nr,nc))
                                stack.append((nr,nc))
                maxArea = max(area, maxArea)
        return maxArea
        
        