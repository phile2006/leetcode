import java.util.*;
class Solution {
    public int[][] merge(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> a[0] - b[0]);

        List<int[]> ret = new ArrayList<>(); 
        int start = intervals[0][0];
        int end = intervals[0][1];
        for(int i = 1; i <intervals.length; i++){
            int s = intervals[i][0];
            int e = intervals[i][1];

            if (s > end){
                ret.add(new int[]{start, end});
                start = s;
                end = e;
            }else{
                end = Math.max(end, e);
            }
        }
        ret.add(new int[]{start, end});

        return ret.toArray(new int[0][]);
    }
}