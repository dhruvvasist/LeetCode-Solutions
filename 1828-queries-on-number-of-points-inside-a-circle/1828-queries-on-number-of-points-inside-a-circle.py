class Solution:
    def countPoints(self, points: list[list[int]], queries: list[list[int]]) -> list[int]:
        answer = []
        for j in queries:
            inside = 0
            for i in points:
                if (i[0] - j[0])**2 + (i[1] - j[1])**2 <= (j[2])**2 :
                    inside+=1
            answer.append(inside)
        return answer
            