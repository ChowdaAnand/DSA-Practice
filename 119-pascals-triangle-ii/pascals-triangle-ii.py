class Solution(object):
    def getRow(self, rowIndex):
        l=[]
        ans=1
        l.append(ans)
        for i in range(1,rowIndex+1):
            ans=ans*(rowIndex-i+1)
            ans=ans//i
            l.append(ans)
        return l

        