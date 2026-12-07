class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        s = list(hamsters)
        count = 0##

        for i,c in enumerate(hamsters):
            if c != "H":
                continue
            if i > 0 and s[i-1] == "D":
                continue
            if i+ 1 < len(s) and s[i+1] == ".":
                count +=1
                s[i+1] = "D"
            elif i > 0 and s[i-1] == ".":
                count +=1
                s[i-1] = "D"
            else:
                return -1
        return count
