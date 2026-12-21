class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        lmax = [0] * n
        rmax = [0] * n

        lmax[0]=height[0]
        for i in range(1,len(height)):
            lmax[i]=max(lmax[i-1],height[i])

        rmax[n-1] = height[n-1]
        for i in range(n-2, -1, -1):
            rmax[i] = max(rmax[i+1], height[i])
        result=0
        for i in range(len(height)):
            result+=min(lmax[i],rmax[i])-height[i]
        return result
            