class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # there are multiple ways we are going to take the simplest one sorting the elements and comparing it.
        return sorted(s) == sorted(t)