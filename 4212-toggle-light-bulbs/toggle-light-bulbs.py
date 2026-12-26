class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ret = []
        for b in bulbs:
            if b in ret:
                ret.remove(b)
            else:
                ret.append(b)
        return sorted(ret)