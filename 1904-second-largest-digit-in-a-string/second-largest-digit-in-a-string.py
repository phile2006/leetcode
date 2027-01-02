class Solution:
    def secondHighest(self, s: str) -> int:
        heap = []
        for i in s:
            if i.isnumeric():
                if -int(i) not in heap:
                    heapq.heappush(heap, -int(i))
        
        if len(heap) <= 1:
            return -1
        heapq.heappop(heap)
        return -heapq.heappop(heap)
