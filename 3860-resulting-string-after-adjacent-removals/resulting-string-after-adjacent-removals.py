class Solution:
    def resultingString(self, s: str) -> str:
        #run with stack over string and use ord() directly 
        if len(s) < 2:
            return s

        stack = []
        stack.append(s[0])
        length = len(s)
        for i in range(1,length):
            if not stack:
                stack.append(s[i])
            elif stack and abs(ord(stack[-1]) - ord(s[i])) == 1:
                stack.pop()
            elif stack and ((stack[-1] == 'a' and s[i] == 'z') or (stack[-1] == 'z' and s[i] == 'a')):
                stack.pop()
            else:
                stack.append(s[i])
        return ''.join(stack)

                