class Solution:
    def replaceDigits(self, s: str) -> str:
        lst = list(s)
        
        for i in range(1,len(s), 2):
            temp = ord(s[i-1])
            temp += int(s[i])
            lst[i] = chr(temp)
        return "".join(lst)