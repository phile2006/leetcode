class Solution:
    def bulbSwitch(self, n: int) -> int:
        k = 0
        while (k+1) * (k+1) <= n:
            k +=1
        return k