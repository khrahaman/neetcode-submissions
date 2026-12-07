class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hsh = {

        }

        for idx, num in enumerate(nums):
            #hsh[num] = idx

            second_num = target - num

            if second_num in hsh and hsh[second_num] != idx:
                return [hsh[second_num], idx]

            hsh[num] = idx
            
