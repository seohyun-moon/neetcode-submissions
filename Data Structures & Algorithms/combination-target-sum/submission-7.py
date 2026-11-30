class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        path = []
        sum = 0

        def dfs(i, sum):
            if sum == target:
                res.append(path.copy())
                return
            elif sum > target:
                return
            elif i >= len(nums):
                return
            path.append(nums[i])
            sum += nums[i]
            dfs(i, sum)
            sub = path.pop()
            sum -= sub
            dfs(i+1, sum)
        dfs(0, 0)
        return res    