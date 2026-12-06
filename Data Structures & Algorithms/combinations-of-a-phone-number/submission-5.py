class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        pair = defaultdict(list)
        pair["2"].extend(["a", "b", "c"])
        pair["3"].extend(["d", "e", "f"])
        pair["4"].extend(["g", "h", "i"])
        pair["5"].extend(["j", "k", "l"])
        pair["6"].extend(["m", "n", "o"])
        pair["7"].extend(["p", "q", "r", "s"])
        pair["8"].extend(["t", "u", "v"])
        pair["9"].extend(["w", "x", "y", "z"])

        res = []
        def add(comb, i):
            if i == len(digits):
                res.append("".join(comb))
                return
            for j in range(len(pair[digits[i]])):
                comb.append(pair[digits[i]][j])
                add(comb, i+1)
                comb.pop()
                
        if not digits:
            return []

        add([], 0)
        return res