class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        l1 = len(numbers)

        for i in range(l1):
            
            new_target = target - numbers[i]

            low = i+1
            high = l1-1

            while (low<=high):
                mid = (low+high)//2

                if numbers[mid] == new_target:
                    return [i+1,mid+1]

                if numbers[mid] > new_target:
                    high = mid-1

                if numbers[mid] < new_target:
                    low = mid+1
        

        