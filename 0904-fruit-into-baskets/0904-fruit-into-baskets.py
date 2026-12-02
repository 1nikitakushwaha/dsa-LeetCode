class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        dict={}
        max_len=0
        l=r=0
        while r<len(fruits):
            if fruits[r] in dict:
                dict[fruits[r]]+=1
            else:
                dict[fruits[r]]=1
            if len(dict)>2:
                dict[fruits[l]] -= 1

                if dict[fruits[l]] == 0:
                    del dict[fruits[l]]

                l+= 1
            if len(dict)<=2:
                max_len = max(max_len, r - l + 1)
            r+=1

        return max_len
            