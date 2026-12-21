class Solution(object):
    def generate(self, numRows):
        def pas(row):
            ans=1
            ans_row=[]
            ans_row.append(1)
            for i in range(1,row):
                ans=ans*(row-i)
                ans=ans//i
                ans_row.append(ans)
            return ans_row
        ans=[]
        for i in range(1,numRows+1):
            ans.append(pas(i))
        return ans


        