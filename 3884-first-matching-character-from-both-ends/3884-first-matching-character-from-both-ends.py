class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        count = 0
        arr = []
        for i in range(n):
            if s[i] == s[n - i - 1]:
                arr.append(i)
        arr.sort()
        if len(arr) > 0:
            return arr[0]
        else:
            return -1        