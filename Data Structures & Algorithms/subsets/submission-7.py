class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        res.append(subset.copy())

        def helper(left):
            for j in range(left, len(nums)):
                subset.append(nums[j])
                res.append(subset.copy())
                helper(j + 1)
                subset.pop()
            return res

        return helper(0)