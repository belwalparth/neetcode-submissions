"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        copies={}
        def copy(orig):
            if orig in copies:
                return copies[orig]
            clone=Node(orig.val)
            copies[orig]=clone
            for nei in orig.neighbors:
                clone.neighbors.append(copy(nei))
            return clone
        if node is None:
            return None
        return copy(node)