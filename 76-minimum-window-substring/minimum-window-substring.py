class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        missing = len(t)
        l = 0
        best_length, best_left = float("inf"), 0

        dic = defaultdict(int)

        for r, c in enumerate(s):
            if need[c] > 0:
                missing -= 1
            need[c] -= 1
            while missing == 0:
                if r - l +1 < best_length:
                    best_left, best_length = l, r -l+1
                need[s[l]] += 1
                if need[s[l]] > 0:
                    missing += 1
                l += 1
        return "" if best_length == float("inf") else s[best_left : best_left + best_length]
