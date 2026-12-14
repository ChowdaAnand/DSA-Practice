class Solution(object):
    def replaceElements(self, arr):
        maxi=-1
        l=[]
        for i in range(len(arr)-1,-1,-1):
            l.append(maxi)
            maxi=max(maxi,arr[i])
        return l[::-1]

        