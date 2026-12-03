class Solution {
    public int rob(int[] nums) {
        return helper(nums);
    }

    public int helper(int[] nums) {
        int rob1 = 0;
        int rob2 = 0;

        for(int n : nums) {
            int newRob = Math.max(rob1 + n, rob2);
            rob1 = rob2;
            rob2 = newRob;
        }
        return rob2;
    }
}