class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        l1 = len(nums)
        if l1==0:
            return 0
        max_len = 1

        num_set = set(nums)
        my_dict = dict.fromkeys(num_set)

        for i in my_dict.keys():
            temp = i 
            count = 1
            if (temp-1) not in my_dict:
                while (temp+1) in my_dict:
                    count +=1
                    temp +=1 
                    if count > max_len:
                        max_len = count

        return max_len



        