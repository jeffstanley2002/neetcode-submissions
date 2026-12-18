class Solution:
    def isValid(self, s: str) -> bool:
        dic={'}':'{',')':'(',']':'['}
        if len(s)%2!=0:
            return False

        stack=[]
        for i in s:
            if i not in dic:
                stack.append(i)
            else:
                if not stack or stack.pop()!=dic[i]:
                    return False
        return stack==[]
        