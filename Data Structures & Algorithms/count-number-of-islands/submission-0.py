class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        directions = [(1,0), (-1,0), (0,-1), (0,1)]

        #loop through each cell and if we havent seen it yet
        #perform dfs 

        ROWS = len(grid) #gives us number of rows in 2d matrcx as elements are rows
        COLS = len(grid[0])

        #we want access to the corridnates themselves
        seen = set()
        stack = []
        islands = 0
        for row in range (ROWS):
            for col in range (COLS):
                if (row, col) not in seen and grid[row][col] == "1":
                    seen.add((row, col))#start dfs from here
                    stack.append((row,col))

                    while stack:
                        currRow,currCol = stack.pop() #destrcuture it 

                        #we wanna explore all of its neighbors

                        #access neighbours by calculating up,righ,left,down
                        for dr,dc in directions:
                            newRow = currRow + dr
                            newCol = currCol + dc

                            #only add if its the neighbour is valid
                            # in the bounds vertically and horizontally
                            # is not seen
                            # and its a 1

                            if(0<=newRow<ROWS and 0<=newCol<COLS and (newRow, newCol) not in seen and grid[newRow][newCol] == "1"):
                                seen.add((newRow,newCol))
                                stack.append((newRow,newCol))
                    #at this point we explored all connected from a certain valid unexplored cell
                    islands+=1
        return islands



