class Solution(object):
    def permuteUnique(self, nums):
        ans=[]
        def perm(ind,nums,ans):
            if ind==len(nums):
                ans.append(nums[:])
                return
            for i in range(ind,len(nums)):
                nums[i],nums[ind]=nums[ind],nums[i]
                perm(ind+1,nums,ans)
                nums[i],nums[ind]=nums[ind],nums[i]
            return ans
        perm(0,nums,ans)
        sol=[]
        for x in ans:
            if x not in sol:
                sol.append(x)
        return sol
        
        