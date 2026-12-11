class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        INF = float("inf")

        pre = [INF] * (m + 1)       
        pre[0] = 0
        p = 0
        for k in range(m):
            while p < n and t[p] != s[k]:
                p += 1
            if p == n:
                break
            p += 1
            pre[k + 1] = p

        suf = [-INF] * (m + 1)     
        suf[m] = n
        q = n
        for k in range(m - 1, -1, -1):
            q -= 1
            while q >= 0 and t[q] != s[k]:
                q -= 1
            if q < 0:
                break
            suf[k] = q

        return any(pre[k] < suf[k + 1] for k in range(m))
            