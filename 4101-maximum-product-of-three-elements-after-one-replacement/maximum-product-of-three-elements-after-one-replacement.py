class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if not nums:
            return 0

        replace = 10**5
        lst = [-abs(n) for n in nums]
        heapq.heapify(lst)
        if len(nums) == 1: 
            return replace
        elif len(nums) == 2:
            val1= heapq.heappop(lst)
            return val1 * replace
        else:
            val1= heapq.heappop(lst)
            val2 = heapq.heappop(lst)
            return val1* val2 * replace