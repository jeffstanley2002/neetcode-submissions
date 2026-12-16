class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        sm=float("inf")
        res=0
        for p in prices:
            cur = min(sm,p)
            if cur != sm:
                sm=cur
                continue
            else:
                res=max(res,p-sm)
        return res


        