class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        mpp={}
        l=[]
        for i in range(len(arr)):
            if arr[i] in mpp:
                mpp[arr[i]]+=1
            else:
                mpp[arr[i]]=1
        for i in mpp:
            if mpp[i]==1:
                l.append(i)
        if len(l)<k:
            return ""
        return l[k-1]
        