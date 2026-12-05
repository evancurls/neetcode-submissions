class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 == 1:
            return False
        n = len(nums)
        target = total // 2
        memo = [[-1] * (target + 1) for _ in range(n + 1)]
        
        for j in range(len(nums)):
            memo[j][0] = True
        def opt(i, j):
            if target == 0:
                return True
            if i >= n or j < 0:
                return False
            if memo[i][j] == -1:
                memo[i][j] = opt(i + 1, j) or opt(i + 1, j - nums[i])
            return memo[i][j]
        return opt(0, target)
        