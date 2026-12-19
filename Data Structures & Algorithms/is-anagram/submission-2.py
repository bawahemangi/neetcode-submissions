class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        c=Counter(s)
        c2=Counter(t)
        if c==c2:
            return True
        return False