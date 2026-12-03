class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l1 = len(nums)
        l_r = [0] * l1
        r_l = [0] * l1

        l_r[0] = nums[0]
        r_l[l1-1] = nums[l1-1]


        for i in range(1,l1):
            l_r[i] = l_r[i-1]*nums[i]
            r_l[l1-i-1] = r_l[l1-i] * nums[l1-i-1]

        res=[0]*l1
        for i in range(l1):
            if (i == 0) and (i < l1-1):
                res[i] = r_l[i+1]
            elif (i == l1-1) and (i > 0):
                res[i] = l_r[i-1]
            elif (i>0) and (i< l1-1):
                res[i] = r_l[i+1] * l_r[i-1]
        return res
            
