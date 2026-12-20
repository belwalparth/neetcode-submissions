class DSU:
    def __init__(self,n) -> None:
        self.parent=list(range(n))
        self.rank=[1]*n
    def find(self,node):
        curr=node
        while curr!=self.parent[curr]:
            self.parent[curr]=self.parent[self.parent[curr]]
            curr=self.parent[curr]
        return curr
    def union(self,u,y):
        pu,py=self.find(u),self.find(y)
        if pu==py:
            return False
        if self.rank[py]>self.rank[pu]:
            pu,py=py,pu
        self.parent[py]=pu
        self.rank[pu]+=self.rank[py]
        return True
    
        
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        dsu=DSU(n)
        res=n
        for u,v in edges:
            if dsu.union(u,v):
                res-=1
        return res