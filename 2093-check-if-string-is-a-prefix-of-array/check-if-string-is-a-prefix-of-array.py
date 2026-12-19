class Solution(object):
    def isPrefixString(self, s, words):
        st=""
        for i in range(len(words)):
            st+=words[i]
            if st==s:
                return True
            if len(st)>len(s):
                return False
        
        return False