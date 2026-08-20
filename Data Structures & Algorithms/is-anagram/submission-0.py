class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            lst = []

            for letter in s:
                lst.append(letter)
            
            for letter in t:
                if letter in lst:
                    lst.pop(lst.index(letter))
            
            if len(lst) == 0:
                return True
        return False
        