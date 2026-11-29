class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # #Optimized solution: TC: O(N), SC: O(N)
        # charS, charT = {}, {}

        # if len(s) != len(t):
        #     return False

        # for c in s:
        #     if c not in charS:
        #         charS[c] = 0
        #     charS[c] += 1
        
        # for c in t:
        #     if c not in charT:
        #         charT[c] = 0
        #     charT[c] += 1
        
        # return charS == charT

        #Brute force solution: TC:O(NlogN), SC: O(1)
        if len(s) != len(t):
            return False
        
        return sorted(s) == sorted(t)