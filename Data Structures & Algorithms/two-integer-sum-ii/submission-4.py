class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        L = 0 
        R = len(numbers) - 1

        while L < R:
            total = numbers[L] + numbers[R]
            if total == target:
                return [1+L,1+R]
            elif total < target:
                L+=1
            else:
                R-=1
        
