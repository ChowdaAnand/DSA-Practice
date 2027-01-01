class Solution(object):
    def fib(self, n):
        def fibi(n):
            if n<=1:
                return n
            return fibi(n-1)+fibi(n-2)
        return fibi(n)    
        