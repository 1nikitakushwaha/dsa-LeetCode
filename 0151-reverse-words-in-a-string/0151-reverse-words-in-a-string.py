class Solution:
    def reverseWords(self, s: str) -> str:
        stack = []
        i = 0

        while i < len(s):
            if s[i] == " ":
                i += 1
            else:
                temp = ""
                while i < len(s) and s[i] != " ":
                    temp += s[i]
                    i += 1
                stack.append(temp)

        result = ""
        while stack:
            result += stack.pop()
            if stack:
                result += " "

        return result
                
            
            