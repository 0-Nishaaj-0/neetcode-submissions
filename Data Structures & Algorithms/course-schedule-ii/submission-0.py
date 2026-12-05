class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        graph = {}

        for n in range(numCourses):
            graph[n] = []

        for course, pre in prerequisites:
            graph[course].append(pre)

        #{0: [1,2,3]}
        currentPath = set()
        completed = set()
        output = []
        def dfs (graph, node):
            if node in completed:
                return True
            if node in currentPath:
                return False

            currentPath.add(node)

            for neighbour in graph[node]:
                if not dfs(graph, neighbour):
                    return False
            #all branches are valid 
            currentPath.remove(node)
            completed.add(node)
            output.append(node)
            return True
        
        for node in range(numCourses):
            if not dfs(graph, node):
                return []
        return output
        