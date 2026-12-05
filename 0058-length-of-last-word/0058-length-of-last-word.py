class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        sList = s.strip().split(' ')
        return len(sList[len(sList)-1])