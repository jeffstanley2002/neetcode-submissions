class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store={}
        for s in strs:
            key=''.join(sorted(s))
            if key not in store:
                store[key]=[]
            store[key].append(s)
        return list(store.values())
        