class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #dreate a function that checks for cycles
        #ensure that all nodes are in seen

        #currentPath = set()
        #completed = set()

        graph = {}

        for i in range(n):
            graph[i] = []
        
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        seen = set()

        def dfs(node, parent):
            seen.add(node)

            for neighbour in graph[node]:
                if neighbour == parent:
                    continue
                if neighbour in seen:
                    return False
                if neighbour not in seen:
                    if not dfs(neighbour, node): #3 calls
                        return False
            return True
        
     
        if not dfs(0,-1): #if cycle is returned return false
            return False
        if len(seen) == n: #
            return True
        
        return False
        

