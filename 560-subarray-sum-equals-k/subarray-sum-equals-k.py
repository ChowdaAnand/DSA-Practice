class Solution(object):
    def subarraySum(self, nums, k):
        mp={0:1}
        sum=0
        count=0
        for i in range(len(nums)):
            sum+=nums[i]
            remove=sum-k
            count+=mp.get(remove,0)
            mp[sum]=mp.get(sum,0)+1
        return count
        