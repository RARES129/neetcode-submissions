class Solution:
    def tribonacci(self, n: int) -> int:
        if n==0:
            return 0
        n0=0
        n1=1
        n2=1
        sol=1
        for _ in range(3,n+1):
            sol=n0+n1+n2
            n0=n1
            n1=n2
            n2=sol
        return sol