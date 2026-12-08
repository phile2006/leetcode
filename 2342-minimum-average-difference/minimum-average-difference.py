class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        sml_v = float("inf")
        ret = len(nums) -1
        prev_sum = 0
        second_sum = sum(nums)
        j = len(nums)

        for i, n in enumerate(nums):
            prev_sum += n
            second_sum -= n
            j -= 1
            if i == len(nums) -1:
                val = (prev_sum // (i+1))
            else:
                val = ((prev_sum // (i+1)) - (second_sum // (j)))
            val = abs(val)
            print(val)
            if val < sml_v:
                sml_v = val
                ret = i
        return ret