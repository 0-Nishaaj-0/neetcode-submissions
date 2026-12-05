class Solution:
    def solve(self, board: List[List[str]]) -> None:
        #run dfs from border

        directions = [(1,0), (-1,0), (0,-1), (0,1)]

        ROWS = len(board)
        COLS = len(board[0])
        seen = set()
        #just explore every neighbour and it to seen
        def dfs(coordinate):
            currRow, currCol = coordinate
            seen.add(coordinate)

            for dr, dc in directions:
                nr = currRow + dr
                nc = currCol + dc

                if (0<=nr<ROWS and 0<=nc<COLS and board[nr][nc] == "O" and (nr,nc) not in seen):
                    dfs((nr,nc))
        

        #start dfs from every border 0

        for row in range(ROWS):
            for col in range(COLS):
                if (row == 0 or row == ROWS - 1 or col == 0 or col == COLS-1) and (row,col) not in seen and board[row][col] == "O":
                    dfs((row,col)) # adds all connected components from border to seen
        
        #mar all surrounded regions with x if they exist

        for row in range(ROWS):
            for col in range(COLS):
                if (row,col) not in seen and board[row][col] == "O":
                    board[row][col] = "X"
        #flip surrounded regions 
        


