from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]

        # [course, prereq] means prereq -> course
        for course, prereq in prerequisites:
            indegree[course] += 1
            adj[prereq].append(course)

        finish = 0
        q = deque()
        order = []

        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)

        while q:
            node = q.popleft()
            order.append(node)
            finish += 1

            for nei in adj[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)

        return order if finish == numCourses else []
