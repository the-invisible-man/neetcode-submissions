class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        req_map = { i:[] for i in range(numCourses)}
        visited = set()

        for a, b in prerequisites:
            req_map[a].append(b)

        def dfs(node):
            nonlocal visited

            if node in visited:
                return False

            if req_map[node] == []:
                return True

            visited.add(node)

            for req in req_map[node]:
                if not dfs(req):
                    return False

            visited.remove(node)
            req_map[node] = []

            return True

        for node in range(numCourses):
            if not dfs(node):
                return False

        return True