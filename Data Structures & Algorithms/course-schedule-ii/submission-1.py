class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = {}

        for n in range (numCourses):
            graph[n] = []

        for course, pre in prerequisites:
            graph[course].append(pre)

        #{0, [1,2,3]}
        seen = set()
        currentPath = set()
        completed = set()
        output = []
        def dfs(node, graph, seen, currentPath,completed):
            seen.add(node)
            currentPath.add(node)

            for neighbour in graph[node]:
                if neighbour in currentPath:
                    return False
                elif neighbour not in seen:
                    if not dfs(neighbour, graph, seen, currentPath, completed):
                        return False
            #all branches explored

            currentPath.remove(node)
            completed.add(node)
            output.append(node)
            return True
        
        for n in range (numCourses):
            if n not in seen:
                if not dfs(n, graph, seen, currentPath, completed):
                    return []
        return output

                



