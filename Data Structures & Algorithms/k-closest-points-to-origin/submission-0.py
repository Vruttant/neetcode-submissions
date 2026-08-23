import heapq
class Solution:
    def getDistance(self, x1, y1, x2, y2):
        return (abs(x1 - x2) ** 2 + abs(y1 - y2) ** 2) ** 0.5

    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        for x, y in points: 
            dist = self.getDistance(0, 0, x, y)
            heapq.heappush(heap, [dist, x, y])

        
        res = []

        for i in range(k):
            dist, x, y = heapq.heappop(heap)
            res.append([x, y])
        
        return res
        