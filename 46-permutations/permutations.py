class Solution(object):
    def permute(self, nums):
        index=0
        ans=[]
        def perm(index,nums,ans):
            if index==len(nums):
                ans.append(nums[:])
                return 
            for i in range(index,len(nums)):
                nums[i],nums[index]=nums[index],nums[i]
                perm(index+1,nums,ans)
                nums[i],nums[index]=nums[index],nums[i]
            return ans
        perm(index,nums,ans)
        return ans
nums=[1,2,3]
obj=Solution()
print(obj.permute(nums))