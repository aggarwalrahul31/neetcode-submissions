class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        for i in range(len(nums)):
            nums_copy = nums.copy()
            nums_copy.pop(i)
            result.append(math.prod(nums_copy))
        return result