class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])

        seen = set()

        directions= [(1,0),(-1,0),(0,1), (0,-1)]
        maxArea = 0

        def dfs(coordinate, grid):
            row,col = coordinate
            seen.add((row,col))
            area = 1
            row, col = (row,col)
            for dr,dc in directions:
                nr = row + dr
                nc = col + dc

                if (0<=nr<ROWS and 0<=nc<COLS and (nr,nc) not in seen and grid[nr][nc] == 1):
                    area+=dfs((nr,nc), grid)
            return area
        


        for row in range(ROWS):
            for col in range(COLS): #start dfs on a cell if its a 1
                if (grid[row][col] == 1 and (row,col) not in seen):
                    islandArea = dfs((row,col),grid)
                    maxArea = max(islandArea, maxArea)
        return maxArea
      
