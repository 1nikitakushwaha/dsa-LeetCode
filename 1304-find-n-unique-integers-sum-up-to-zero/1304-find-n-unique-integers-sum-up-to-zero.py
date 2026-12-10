class Solution:
    def sumZero(self, n: int) -> list[int]:
        if n==1:
            return [0]
        if n==2:
            return[-1,1]
        output=[0]
        for i in range(1,n-1):
            output.append(i)
        sum=0
        for num in output:
            sum+=num
        output.append(-sum)
        return output