class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        #start dfs from pacific cells and add all connected components to its seen set if its not seen and explore it only if its greater than current node

        ROWS = len(heights)
        COLS = len(heights[0])
        atlantic = set()
        pacific = set()
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        def dfs(node, seen):
            r,c = node
            seen.add(node)

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if (0<=nr<ROWS and 0<=nc<COLS and heights[nr][nc] >= heights[r][c] and (nr,nc) not in seen):
                    dfs((nr,nc), seen)

        # run dfs from atlantic
        for r in range(ROWS):
            for c in range(COLS):

                if r ==ROWS - 1 or c == COLS - 1:
                    if (r,c) not in atlantic:
                        dfs((r,c), atlantic)
                
                if r == 0 or c == 0:
                    if (r,c) not in pacific:
                        dfs((r,c), pacific)
        output = []
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in pacific and (r,c) in atlantic:
                    output.append([r,c])
        return output
        