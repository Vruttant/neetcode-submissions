import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = [] 
        
        for num in nums:
            heapq.heappush(heap, -num)
        
        res = float('-inf')
        for i in range(k):
            res = -1 * heapq.heappop(heap)
        
        return res

