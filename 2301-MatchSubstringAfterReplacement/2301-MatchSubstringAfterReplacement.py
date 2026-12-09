# Last updated: 12/9/2026, 8:24:37 PM
1class Solution:
2    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
3        can_map = [[False] * 128 for _ in range(128)]
4        for c in range(128):
5            can_map[c][c] = True
6        for old, new in mappings:
7            can_map[ord(old)][ord(new)] = True
8
9        n, m = len(s), len(sub)
10        for i in range(n - m + 1):
11            j = 0
12            while j < m and can_map[ord(sub[j])][ord(s[i + j])]:
13                j += 1
14            if j == m:
15                return True
16        return False