class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False
        
        lst = {

        } # "char":"freq"

        for elmnt in s.lower():
            lst[elmnt] = lst.get(elmnt, 0) + 1
        
        for elmnt in t.lower():
            lst[elmnt] = lst.get(elmnt, 2) - 1

        for val in lst.values():
            if val != 0:
                return False
        return True
