class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if not nums:
            return 0

        replace = 10**5
        lst = [(-abs(n), 0 if n < 0 else 1) for n in nums]
        heapq.heapify(lst)
        if len(nums) == 1: 
            return replace
        elif len(nums) == 2:
            val1, positiv= heapq.heappop(lst)
            if positiv == 1: # 1 means positiv, since heapq is min heap have make positiv again
                val1 = -val1
            return val1 * -replace if val1 < 0 else val1 * replace
        else:
            val1, positiv1= heapq.heappop(lst)
            val2, positiv2 = heapq.heappop(lst)
            if positiv1 == 1:
                val1 = -val1
            if positiv2 == 1:
                val2 = -val2
            if positiv1 == positiv2:
                return val1 * val2 * replace
            else:
                return val1* val2 * -replace