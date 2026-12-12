class Solution {
    public int[] twoSum(int[] numbers, int target) {
        // HashMap<Integer, Integer> numMap = new HashMap<>();
        // for(int i=0; i<numbers.length; i++){
        //     int complement = target - numbers[i];
        //     if (numMap.containsKey(complement)){
        //         return new int[]{numMap.get(complement) + 1, i + 1};
        //     }
        //     numMap.put(numbers[i], i);
        // }
        // return new int[]{};

        int l = 0;
        int r = numbers.length - 1;
        while (l<r){
            int currSum = numbers[l] + numbers[r];
            if (currSum == target)
                return new int[]{l+1, r+1};
            else if(currSum < target) l++;
            else r--;    
        }
        return new int[]{};
    }
}