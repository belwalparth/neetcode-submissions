class DSU:
    def __init__(self,n) -> None:
        self.parent=[i for i in range(n)]
        self.components=n
        self.rank=[1]*n
    def find(self,node):
        curr=node
        while curr!=self.parent[curr]:
            self.parent[curr]=self.parent[self.parent[curr]]
            curr=self.parent[curr]
        return curr
    def union(self,u,v):
        pu,pv=self.find(u),self.find(v)
        if pu==pv:
            return False
        if self.rank[pv]>self.rank[pu]:
            pu,pv=pv,pu
        self.parent[pv]=pu
        self.rank[pu]+=self.rank[pv]
        self.components-=1
        return True

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        dsu=DSU(len(edges)+1)
        res=[-1,-1]
        for u,v in edges:
            if not dsu.union(u,v):
                res=[u,v]
        return res