class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        seen = set()
        graph = {}
        count = 0
        for i in range(n):
            graph[i] = []
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)

        def dfs(node): #all we want is for dfs to add things to seen set. as well use that to determine connected components
            seen.add(node)

            for neighbour in graph[node]:
                if neighbour not in seen:
                    dfs(neighbour)

        for node in range(n):
            if node not in seen:
                dfs(node) #once this returns all connected components to it have been added to seen
                count+= 1
        return count

        