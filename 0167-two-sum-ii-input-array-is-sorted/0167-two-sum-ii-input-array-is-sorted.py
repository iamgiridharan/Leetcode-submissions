class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # ele=[]
        # l=0
        # r=len(numbers)-1
        # while l<r:
        #     curr_sum=numbers[l]+numbers[r] 
        #     if curr_sum==target:
        #         return [l+1,r+1]
        #     elif curr_sum<target:
        #         l+=1
        #     else:
        #         r-=1
        # return [] 
        num_dict = {}
        for i in range(len(numbers)):
            complement = target - numbers[i]
            if complement in num_dict:
                return [num_dict[complement] + 1, i + 1]
            num_dict[numbers[i]] = i
        return []                           