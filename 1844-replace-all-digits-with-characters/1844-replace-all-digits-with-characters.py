class Solution:
    def replaceDigits(self, s: str) -> str:
        def shift(c, x):
            return chr(ord(c)+x)
        s = list(s)    
        for i in range(len(s)):
            if i%2 == 1:
                s[i] = shift(s[i-1], int(s[i]))
        return "".join(s)        
