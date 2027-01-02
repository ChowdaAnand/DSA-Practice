class Solution(object):
    def secondHighest(self, s):
        ans=[]
        for i in range(len(s)):
            if s[i].isalpha():
                continue
            else:
                ans.append(s[i])
        if len(ans)==0:
            return -1
        else:
            lar=ans[0]
            sec=-1
            for i in range(len(ans)):
                if ans[i]>lar:
                    sec=lar
                    lar=ans[i]
                elif ans[i]>sec and ans[i]!=lar:
                    sec=ans[i]
        return int(sec)

        