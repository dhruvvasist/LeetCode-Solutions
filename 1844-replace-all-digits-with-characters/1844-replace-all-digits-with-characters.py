class Solution:
    def replaceDigits(self, s: str) -> str:
        out = []
        for index, char in enumerate(s):
            if index%2==0:
                out.append(char)
            else:
                out.append(chr(ord(s[index-1])+int(char)))


        return "".join(out)