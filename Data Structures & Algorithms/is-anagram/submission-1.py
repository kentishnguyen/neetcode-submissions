class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s2 = sorted(s)
        t2 = sorted(t)
        if len(s2) != len(t2):
            return False;
        for i in range(0, len(s2)):
            if (s2[i] != t2[i]):
                return False;
        return True;