class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        graph = {}

        for n in range(numCourses):
            graph[n] = []
        
        for edges in prerequisites:
            a,b = edges
            graph[a].append(b)
        #adjacency list created
        #{0:[1], 1:[0]}
        seen = set()
        currentPath = set()

        def dfs(graph, seen, node):
            seen.add(node)
            currentPath.add(node)

            for neighbour in graph[node]:
                if neighbour in currentPath: #if neighbour is in current path return True
                    return True
                elif neighbour not in seen:
                    if dfs(graph,seen, neighbour): #return true to my caller
                        return True
        #its not a connected 
            currentPath.remove(node)
            return False
        
        for n in range(numCourses):
            if n not in seen:
                if dfs(graph, seen, n):
                    return False
        return True


