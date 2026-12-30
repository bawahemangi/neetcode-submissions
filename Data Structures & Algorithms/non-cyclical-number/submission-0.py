class Solution:
    def isHappy(self, n: int) -> bool:
        seen=set()
        while n not in seen:
            seen.add(n)
            n=self.sumofSq(n)
            if n==1:
                return True
        return False

    def sumofSq(self,n):
        summ=0
        while n:
            digit=n%10
            summ+=digit**2

            n//=10

        return summ