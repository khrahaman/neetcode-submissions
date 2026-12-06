class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        frqncy = {

        } # "list element":"frequency"

        for n in nums:
            if n in frqncy:
                return True
            else:
                frqncy[n] = 1
        return False