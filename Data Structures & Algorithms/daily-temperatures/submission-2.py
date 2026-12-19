class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        biggest=0
        stack=[]
        res=[0]*len(temperatures)
        for day,t in enumerate(temperatures): 
            while stack and t > stack[-1][1]:
                cur=stack.pop()
                res[cur[0]] = day-cur[0]
                 
            biggest = max(biggest,t)
            stack.append((day,t))
        return res

            



        