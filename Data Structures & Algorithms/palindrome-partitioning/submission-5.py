class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = []
        
        def dfs(i, tmp):
            if i == len(s):
                if not tmp:
                    res.append(path.copy())
                return
            tmp.append(s[i])
            if isPal(tmp):
                path.append("".join(tmp))
                dfs(i+1, [])
                path.pop()
            dfs(i+1, tmp)
            tmp.pop()
        
        def isPal(tmp):
            if len(tmp) == 1:
                return True
            l, r = 0, len(tmp) - 1
            while l < r:
                if tmp[l] != tmp[r]:
                    return False
                l += 1
                r -= 1
            return True
        
        dfs(0, [])
        return res