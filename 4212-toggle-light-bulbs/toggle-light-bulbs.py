class Solution(object):
    def toggleLightBulbs(self, bulbs):
        l=[]
        stt={}
        for i in range(len(bulbs)):
            if bulbs[i] in stt:
                stt[bulbs[i]]+=1
            else:
                stt[bulbs[i]]=1
        for key in stt:
            if stt[key]%2!=0:
                l.append(key)
        l.sort()
        return l



        