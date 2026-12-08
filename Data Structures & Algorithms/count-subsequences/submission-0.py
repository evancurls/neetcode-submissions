class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        if len(s) < len(t):
            return 0
        
        #dp represents left pointer and right pointer
        dp = {}
        def dfs(l,r):
            if r == len(t):
                return 1
            if l == len(s):
                return 0
            
            if (l,r) in dp:
                return dp[(l,r)]

            total = dfs(l + 1, r)
            if s[l] == t[r]:
                total += dfs(l + 1, r + 1)
            dp[(l,r)] = total
            return total

        return dfs(0,0)