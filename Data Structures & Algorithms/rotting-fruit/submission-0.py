class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #perform bfs first intitialize the que with all rotten fruit . each minute the enitre next level must be infected

        que= deque()
        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        ROWS = len(grid)
        COLS = len(grid[0])
        seen = set()

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 2 and (row,col) not in seen:
                    seen.add((row,col))
                    que.append((row,col))
        minute = 0
        while que:
            changed = False
            for n in range(len(que)):
                currRow, currCol = que.popleft()

                for dr,dc in directions:
                    nr = currRow + dr
                    nc = currCol + dc

                    if (0<=nr<ROWS and 0<=nc<COLS and grid[nr][nc] == 1 and (nr,nc) not in seen):
                        seen.add((nr,nc))
                        que.append((nr,nc))
                        changed = True
            if changed:
                minute += 1
        
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1 and (row, col) not in seen:
                    return -1

        return minute

        



