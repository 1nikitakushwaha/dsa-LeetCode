class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        greater=candies[0]
        result=[]
        for i in range(1,len(candies)):
            if candies[i]>greater:
                greater=candies[i]

        for nums in candies:
            maxi=nums+extraCandies
            if maxi>=greater:
                result.append(True)
            else: 
                result.append(False)
        return result
            