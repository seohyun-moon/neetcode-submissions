class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = defaultdict(list)
        for s in strs:
            ana = [0] * 26
            for c in s:
                ana[ord(c)-ord("a")] += 1
            res[tuple(ana)].append(s)
        
        return list(res.values())