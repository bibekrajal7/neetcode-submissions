class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        store = {}

        for i , num in enumerate(nums):
            needed = target - num
            if needed in store:
                return [store[needed], i]
            else:
                store[num] = i

            




