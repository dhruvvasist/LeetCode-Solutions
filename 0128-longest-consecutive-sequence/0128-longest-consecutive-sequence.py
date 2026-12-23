class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        length = 0
        numset = set(nums)
        for i in numset:
            if (i-1) not in numset:
                count = 1
                current = i
                while (current+1) in numset:
                    current+=1
                    count+=1
                length = max(length, count)
        return length
                