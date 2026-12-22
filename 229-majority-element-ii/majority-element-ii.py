class Solution(object):
    def majorityElement(self, nums):
        l=[]
        mini=(len(nums)//3)+1
        count1=0
        count2=0
        ele1=float('-inf')
        ele2=float('-inf')
        for i in range(len(nums)):
            if count1==0 and nums[i]!=ele2:
                count1=1
                ele1=nums[i]
            elif count2==0 and nums[i]!=ele1:
                count2+=1
                ele2=nums[i]
            elif nums[i]==ele1:
                count1+=1
            elif nums[i]==ele2:
                count2+=1
            else:
                count1-=1
                count2-=1
        c1=0 
        c2=0
        for i in range(len(nums)):
            if nums[i]==ele1:
                    c1+=1
            elif nums[i]==ele2:
                    c2+=1
        if c1>=mini:
            l.append(ele1)
        if c2>=mini:
            l.append(ele2)
        return l
            
        