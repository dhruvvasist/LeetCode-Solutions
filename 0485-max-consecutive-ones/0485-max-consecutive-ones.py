class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        out = 0
        for i in range(len(nums)):
            if nums[i] == 1 and (i==0 or nums[i-1] == 0):
                count = 1
                current = i
                while current<len(nums)-1 and nums[current+1] == 1:
                    count+=1
                    current+=1
                out = max(out, count)
        return out