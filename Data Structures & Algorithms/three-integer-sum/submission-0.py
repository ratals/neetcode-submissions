class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for a, ele in enumerate(nums):
            if a>0 and ele == nums[a-1]:
                continue
            l, r = a+1, len(nums)-1

            while l < r:

                target = 0

                Tsum = nums[a] + nums[l] + nums[r]
                if Tsum > target:
                    r -= 1
                elif Tsum < target:
                    l += 1
                else:
                    res.append([nums[a], nums[l], nums[r]])

                    l += 1
                    while nums[l] == nums[l-1] and l<r:
                        l += 1
        return res

            

