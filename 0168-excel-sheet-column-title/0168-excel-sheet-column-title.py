# class Solution:
#     def convertToTitle(self, columnNumber: int) -> str:
#         out = []
#         divider = 26
#         while columnNumber > 0:
#             if columnNumber%26>0:
#                 out.append(str(ord('A')-1+(columnNumber%26)))
#                 columnNumber-=columnNumber%26
#             elif columnNumber/divider == 0:
#                 out.append(str(ord('A')-1+(columnNumber/divider)))
#                 columnNumber-=columnNumber/divider
#                 divider*=26

            
#         return "".join(reversed(out))

class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        out = []
        while columnNumber > 0:
            columnNumber -= 1
            out.append(chr(ord('A') + (columnNumber % 26)))
            columnNumber //= 26
        return "".join(reversed(out))
