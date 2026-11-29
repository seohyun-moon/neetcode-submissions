class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums)
        i = len(nums) - k + 1

        while i > 0:
            res = heapq.heappop(nums)
            i -= 1
        
        return res