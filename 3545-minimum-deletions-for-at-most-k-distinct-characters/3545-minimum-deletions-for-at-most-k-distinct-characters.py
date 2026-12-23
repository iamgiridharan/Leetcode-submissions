class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0] * 26
        for c in s:
            freq[ord(c) - ord('a')] += 1
        new_arr = []
        for f in freq:
            if f > 0 :
                new_arr.append(f)
        new_arr.sort()

        deletions = 0
        for i in range(0, len(new_arr) - k):
            deletions += new_arr[i]
        return deletions    


            