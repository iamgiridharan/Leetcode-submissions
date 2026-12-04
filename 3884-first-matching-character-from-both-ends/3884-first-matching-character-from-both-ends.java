class Solution {
    public int firstMatchingIndex(String s) {
        int n = s.length();
        List<Integer> arr = new ArrayList<>();
        for(int i=0; i<n; i++){
            char ch = s.charAt(i);
            if (ch == s.charAt(n-i-1)){
                arr.add(i);
            }
        }
        Collections.sort(arr);
        if (arr.size() > 0) return arr.get(0);
        else return -1;
    }
}