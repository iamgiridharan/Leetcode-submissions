class Solution {
    public int minDeletion(String s, int k) {
        int[] freq = new int[26];
        for(char c : s.toCharArray()){
            freq[c-'a']++;                    
        }
        int f=0;
        ArrayList<Integer> arr = new ArrayList<>();
        for(int i :freq){
            if(i>0){  
                arr.add(i);
            }
        }
        if (arr.size() <= k) {
            return 0;
        }

        Collections.sort(arr);
        int deletions = 0;
        for (int i = 0; i < arr.size() - k; i++) {
            deletions += arr.get(i);
        }

        return deletions;
    }
}