class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegree=[0] *numCourses
        adj=[[]for _ in range(numCourses)]
        for src,dst in prerequisites:
            indegree[dst]+=1
            adj[src].append(dst)
        q=deque()
        for n in range(numCourses):
            if indegree[n]==0:
                q.append(n)
        finish=0
        while q:
            finish+=1
            course=q.popleft()
            for i in adj[course]:
                indegree[i]-=1
                if indegree[i]==0:
                    q.append(i)
        return finish==numCourses