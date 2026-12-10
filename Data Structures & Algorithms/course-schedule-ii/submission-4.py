class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        #create an adjacency list
        graph = {}
        for n in range(numCourses):
            graph[n] = []
        
        for course, pre in prerequisites:
            graph[course].append(pre)
        
        seen = set()
        completed = set()
        currentPath = set()
        output = []
        def dfs(graph, seen, currentPath, completed, node):
            
            if node in completed:
                return True
            
            seen.add(node)
            currentPath.add(node)

            for neighbour in graph[node]:
                if neighbour in currentPath:
                    return False
                if neighbour in seen:
                    continue
                if neighbour not in seen:
                    if not dfs(graph, seen, currentPath, completed, neighbour):
                        return False

            currentPath.remove(node)
            completed.add(node)
            output.append(node)
            return True
        
        for n in range(numCourses):
            if not dfs(graph,seen, currentPath, completed, n):
                return []
        return output