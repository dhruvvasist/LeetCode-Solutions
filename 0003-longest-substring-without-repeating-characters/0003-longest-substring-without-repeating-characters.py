class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest, pl = 1, 1
        if len(s) < 1:
            return 0

        for i in range(len(s)):
            longest = max(longest, pl)
            pl = 1
            j = i
            seen = set()
            seen.add(s[i])
            while 0<j+1<len(s) and s[j+1] not in seen:
                seen.add(s[j+1])
                pl+=1
                j+=1
        return longest