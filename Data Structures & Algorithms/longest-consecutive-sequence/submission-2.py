class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        output = []
        sorted_nums = sorted(list(set(nums)))
        if len(sorted_nums) > 0:
            for i in range(len(sorted_nums)):
                if i==0:
                    output.append([sorted_nums[i]])
                elif (output[-1][-1] == sorted_nums[i]-1):
                    output[-1].append(sorted_nums[i])
                else:
                    output.append([sorted_nums[i]])
            return (len(max(output,key=len)))
        else:
            return (0) 
        