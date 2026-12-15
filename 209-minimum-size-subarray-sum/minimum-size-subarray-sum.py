class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        l,r = 0,0
        run_sum = 0
        min_sum = float("inf")

        while r <len(nums):
            run_sum += nums[r]
            while run_sum >= target:
                min_sum = min(min_sum, r-l+1)
                run_sum -= nums[l]
                l +=1                    
            r +=1
        return 0 if min_sum == float("inf") else min_sum