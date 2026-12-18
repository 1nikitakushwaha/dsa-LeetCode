class Solution:
    def minCost(self, colors: str, neededTime: list[int]) -> int:
        cost=0
        for i in range(1,len(colors)):
            if colors[i]==colors[i-1]:
                if neededTime[i]>neededTime[i-1]:
                    cost+=neededTime[i-1]
                elif neededTime[i]<neededTime[i-1]:
                    cost+=neededTime[i]
                else:
                    neededTime[i]==neededTime[i-1]
                    cost+=neededTime[i]
                neededTime[i] = max(neededTime[i], neededTime[i-1])
        return cost
                
                    