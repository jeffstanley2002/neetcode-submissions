class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        goal=list(s1)
        cur=[]
        l=0
        
        for r in range(len(s2)):
            cur.append(s2[r])
            while len(cur)>len(goal):
                cur.remove(s2[l])
                l+=1
            
            lent = r-l+1
            if lent==len(goal) and sorted(goal)==sorted(cur):
                return True
        return False
        