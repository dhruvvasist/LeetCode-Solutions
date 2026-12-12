class Solution:
    def countSegments(self, s: str) -> int:
        count = 0
        for i in s.split(" "):
            if i == " " or i == "":
                pass
            else:
                count +=1
        return count