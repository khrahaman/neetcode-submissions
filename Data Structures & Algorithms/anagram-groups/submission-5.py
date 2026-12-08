class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        

        anagram = {}

        for word in strs:

            sorted_word = "".join(sorted(word))

            anagram.setdefault(sorted_word, []).append(word)

        out_lst = []

        for value in anagram.values():
            out_lst.append(value)
        return out_lst