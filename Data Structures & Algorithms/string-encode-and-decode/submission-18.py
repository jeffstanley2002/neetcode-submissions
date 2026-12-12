class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for s in strs:
            res+=f"{len(s)}#{s}"
        print(res)
        return res
        

    def decode(self, s: str) -> List[str]:
        res=[]
        i=0
        while i<len(s):
            ch=s.index('#',i)
            l = int(s[i:ch])
            val=s[ch+1:ch+1+l]
            res.append(val)
            i=ch+l+1
        return res
