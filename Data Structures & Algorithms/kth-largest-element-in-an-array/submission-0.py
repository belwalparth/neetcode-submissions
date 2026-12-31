class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        min_heap=[-num for num in nums]
        heapq.heapify(min_heap)
        length=len(min_heap)-k
        while len(min_heap)>length+1:
            heapq.heappop(min_heap)
        return -min_heap[0]