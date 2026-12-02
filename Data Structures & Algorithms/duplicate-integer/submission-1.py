class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count_dict = dict()
        for i in nums:
            if i in count_dict.keys():
                return True
            else:
                count_dict[i] = 1
        return False
        