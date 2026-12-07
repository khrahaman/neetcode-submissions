class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # sort every letter of list elements
            # set() => problem: it will remove duplicates

        # store the anagrams as value and the sorted word as key
        # return each value as lists within a list

        anagram = {}

        for element in strs:
            
            sorted_elm = self.sorted_word(element)

            anagram.setdefault(sorted_elm, []).append(element)
   

        out_lst = []
        for lst in anagram.values():
            out_lst.append(lst)
        return out_lst

    def sorted_word(self, word):

        freq = [0]*26
        sorted_str = ""

        for char in word:
            freq[ord(char) - 97] += 1
        
        for inx, count in enumerate(freq):
            sorted_str += count*chr(inx + 97)
        
        return sorted_str
