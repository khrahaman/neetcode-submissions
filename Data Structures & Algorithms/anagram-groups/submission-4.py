class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        

        anagram = {}

        for element in strs:
            sorted_elm = "".join(sorted(element))
            anagram.setdefault(sorted_elm, []).append(element)

        out_lst = []
        for lst in anagram.values():
            out_lst.append(lst)
        return out_lst