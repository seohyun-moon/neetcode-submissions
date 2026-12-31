class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-s for s in stones]
        heapq.heapify(heap)

        while len(heap) >= 2:
            m = - heapq.heappop(heap)
            n = - heapq.heappop(heap)
            if m > n:
                heapq.heappush(heap, n-m)
        
        if len(heap) == 1:
            return - heap[0]
        else:
            return 0