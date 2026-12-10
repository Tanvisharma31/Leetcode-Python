# Last updated: 12/10/2026, 8:33:19 PM
1class Solution:
2    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
3        final = {}
4        for old, new in reversed(operations):
5            final[old] = final.get(new, new)
6        return [final.get(old, old) for old in nums]