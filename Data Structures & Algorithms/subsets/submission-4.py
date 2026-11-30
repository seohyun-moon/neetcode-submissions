class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        res.append(subset.copy())

        def helper(subset, res, left, nums):
            for j in range(left, len(nums)):
                subset.append(nums[j])
                res.append(subset.copy())
                helper(subset, res, j + 1, nums)
                subset.pop()
            return res

        return helper(subset, res, 0, nums)