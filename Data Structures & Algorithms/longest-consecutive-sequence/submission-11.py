class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        uniq=set(nums)
        res=0
        for n in nums:
            if n-1 not in uniq:
                count=0
                i=n
                while i in uniq:
                    i+=1
                    count+=1
                res=max(res,count)
        return res