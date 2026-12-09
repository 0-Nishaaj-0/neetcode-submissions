class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        #start bfs from treasure chests

        que = deque()

        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        ROWS = len(grid)
        COLS = len(grid[0])
        seen = set()

        for row in range(ROWS):
            for col in range(COLS):
                if (row, col) not in seen and grid[row][col] == 0:
                    seen.add((row,col))
                    que.append((row,col))
        #inititalized que with trasure chests
        level = 0
        while que:

            for n in range (len(que)):
                r, c = que.popleft()
                grid[r][c] = level

                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc

                    if (0<=nr<ROWS and 0<=nc<COLS and (nr,nc) not in seen and grid[nr][nc] != -1):
                        seen.add((nr,nc))
                        que.append((nr,nc))
            level += 1
            

        