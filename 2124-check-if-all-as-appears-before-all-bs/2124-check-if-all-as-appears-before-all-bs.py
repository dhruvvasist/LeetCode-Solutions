class Solution:
    def checkString(self, s: str) -> bool:
        firstB=s.find('b') if s.find('b')!=-1 else len(s)
        for index in range(len(s)):
            if s[index] == 'a':
                if index>firstB:
                    return False
        return True
                
