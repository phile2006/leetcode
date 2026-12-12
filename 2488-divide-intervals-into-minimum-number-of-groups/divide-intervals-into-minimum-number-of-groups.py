class Solution:
    def minGroups(self, intervals: list[list[int]]) -> int:
        # test intervals qould be 1,5 1,10 2,3 5,10 6,8 
        intervals.sort()
        heap = []
        heapq.heapify(heap)
        best = 0

        for inter in intervals:
            while heap and heap[0] < inter[0]: # needs heap check if every val is smaller than 
                heapq.heappop(heap)
            heapq.heappush(heap, inter[1])
            best = max(best, len(heap))

        return best
