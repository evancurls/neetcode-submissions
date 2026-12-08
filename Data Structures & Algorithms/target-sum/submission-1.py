class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        #define dp as (index, total) -> # of ways
        dp = {}
        n = len(nums)

        #with k defined as the target, i as the index
        def opt(i, k):
            if i == n:
                if k == target:
                    return 1
                else:
                    return 0

            if (i, k) in dp:
                return dp[(i, k)]
            
            dp[(i, k)] = (
                opt(i + 1, k + nums[i]) +
                opt(i + 1, k - nums[i])
            )
            return dp[(i,k)]

        return opt(0,0)
        