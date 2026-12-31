class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        min_heap=[-num for num in nums]
        heapq.heapify(min_heap)
        length=len(min_heap)-k
        while k>1:
            heapq.heappop(min_heap)
            k-=1
        return -min_heap[0]