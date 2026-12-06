class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        pair = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl",
        "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}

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