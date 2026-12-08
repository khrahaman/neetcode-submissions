class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freq = {

        }

        for num in nums:
            freq[num] = freq.setdefault(num, 0) + 1

        out_lst = []
        while k:
            max_key = max(freq, key = freq.get)
            out_lst.append(max_key)

            freq[max_key] = 0
            k-=1
        return out_lst
