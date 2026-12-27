class Solution:
    def trafficSignal(self, timer: int) -> str:
        ret = "Invalid"
        if timer == 0:
            ret = "Green"
        elif timer == 30:
            ret = "Orange"
        elif 30 < timer <= 90:
            ret = "Red"
        
        return ret