class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {}

        for n in range(numCourses):
            graph[n] = []

        for course, prereq in prerequisites:
            graph[course].append(prereq)

        #{0: [1,2,3]}
        completed = set()
        currentPath = set()

        def dfs(graph, node):

            if node in completed:
                return True
            if node in currentPath:
                return False
            
            currentPath.add(node)

            for neighbour in graph[node]:
                if not dfs(graph, neighbour):
                    return False
            completed.add(node)
            currentPath.remove(node) #remove from path 
            
            return True
        
        #reachability 
        for n in range (numCourses):
            if n not in completed:
                if not dfs(graph,n):
                    return False
        return True