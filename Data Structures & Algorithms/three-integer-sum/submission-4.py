class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        uniq=list(sorted((nums)))
        res=[]
        for i in range(len(uniq)):
            cur=uniq[i]
            l,r=i+1,len(uniq)-1

            while l<r:
                tot=cur+uniq[l]+uniq[r]
                if tot > 0:
                    r-=1
                elif tot <0:
                    l+=1
                else:
                    new=[cur,uniq[l],uniq[r]]
                    if new not in res:
                        res.append(new)
                    l+=1
                    r-=1
        return res
        