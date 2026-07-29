class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        for i in range(len(nums)):
            num_pop = nums[:]
            num_pop.pop(i)
            output.append(math.prod(num_pop))
        return (output)
        