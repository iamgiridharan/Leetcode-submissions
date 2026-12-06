class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        # n = len(nums)
        # l = 0
        # r = n-1
        # pos = n-1
        # res = [0] * n
        # while l<=r:
        #     leftSq = nums[l] * nums[l]
        #     rightSq = nums[r] * nums[r]
        #     if leftSq > rightSq:
        #         res[pos] = leftSq
        #         l+=1
        #     else:
        #         res[pos] = rightSq
        #         r-=1
        #     pos-=1
        # return res  
        ans = collections.deque()
        l = 0
        r = len(nums) - 1
        while l <= r:
            left = abs(nums[l])
            right = abs(nums[r])
            if left > right:
                ans.appendleft(left * left)
                l += 1
            else:
                ans.appendleft(right * right)  
                r -= 1
        return list(ans)          