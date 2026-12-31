
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for i, j in points:
            dist = i * i + j * j
            heapq.heappush(heap, [-dist, i, j])
            if len(heap) > k:
                heapq.heappop(heap)
        return [[i, j] for _, i, j in heap]   