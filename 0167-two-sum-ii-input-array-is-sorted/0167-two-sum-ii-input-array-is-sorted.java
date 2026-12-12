class Solution {
    public int[] twoSum(int[] numbers, int target) {
        HashMap<Integer, Integer> numMap = new HashMap<>();
        for(int i=0; i<numbers.length; i++){
            int complement = target - numbers[i];
            if (numMap.containsKey(complement)){
                return new int[]{numMap.get(complement) + 1, i + 1};
            }
            numMap.put(numbers[i], i);
        }
        return new int[]{};
    }
}