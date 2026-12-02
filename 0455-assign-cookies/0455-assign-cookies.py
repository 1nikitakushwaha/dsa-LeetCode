class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        L=R=0
        count=0
        while L<len(g) and R<len(s):
            if g[L]<=s[R]:
                count+=1
                L+=1
            R+=1
            
        return count


