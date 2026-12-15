class Solution(object):
    def longestConsecutive(self, nums):
        longest=0
        nums=set(nums)
        for i in nums:
            if i-1 not in nums:
                count=1
                x=i
                while x+1 in nums:
                    x=x+1
                    count+=1
                longest=max(count,longest)
        return longest


        