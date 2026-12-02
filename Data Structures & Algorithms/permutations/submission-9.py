class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        perms = [[]]
        for n in nums:
            new_perms = []
            for p in perms:
                for i in range(len(p) + 1):
                    perms_copy = p.copy()
                    perms_copy.insert(i, n)
                    new_perms.append(perms_copy)
            perms = new_perms
        return perms