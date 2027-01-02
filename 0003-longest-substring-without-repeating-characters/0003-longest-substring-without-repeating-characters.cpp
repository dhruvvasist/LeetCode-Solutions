class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        int left = 0, right = 0, maxLen= 0, n = s.length(), len;
        vector<int> seen(256,-1);
        while (right < n){
            if (seen[s[right]] != -1){
                if (seen[s[right]] >= left){
                    left = seen[s[right]] + 1;
                }
            }
            len = right - left + 1;
            maxLen = max(len, maxLen);
            seen[s[right]] = right;
            right++;
        }
        return maxLen;
    }
};