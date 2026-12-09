class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = {}
        for old, new in mappings:
            allowed.setdefault(old, set()).add(new)

        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            for j in range(m):
                c = s[i + j]
                if c != sub[j] and c not in allowed.get(sub[j], set()):
                    break
            else:
                return True
        return False