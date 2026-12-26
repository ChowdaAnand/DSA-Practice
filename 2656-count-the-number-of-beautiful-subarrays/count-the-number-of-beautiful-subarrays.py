class Solution(object):
    def beautifulSubarrays(self, nums):
        k=0
        mpp={}
        mpp[0]=1
        xr=0
        count=0
        for i in range(len(nums)):
            xr=xr^nums[i]
            x=xr^k
            if x in mpp:
                count+=mpp[x]
            if xr in mpp:
                mpp[xr]+=1
            else:
                mpp[xr]=1
        return count

        