class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        ret = nums.copy()
        indexes = {}

        for i, n in enumerate(ret):
            indexes[n] = i
        
        for ori, rep in operations:
            index = indexes[ori]
            ret[index] = rep
            indexes[rep] = index
            #indexes[index] = null
        
        return ret