class Solution:
    def numDecodings(self, s: str) -> int:
        if not s or s[0] == '0':
            return 0
        n = len(s)
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 1

        for i in range(2, len(s) + 1):
            # single digit choice
            if 0 < int(s[i - 1]) <= 9:
                dp[i] += dp[i - 1]
            
            # two digit choice
            if 10 <= int(s[i - 2: i]) <= 26:
                dp[i] += dp[i - 2]
            
        return dp[n]
