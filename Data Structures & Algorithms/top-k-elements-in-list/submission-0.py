class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d1={}
        
        for i in nums:
            if i in d1:
                d1[i] +=1
            else:
                d1[i] = 1
        s_d = sorted(d1, key=d1.get, reverse = True)[:k]

        return s_d

        