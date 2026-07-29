from collections import Counter

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        self.nums = nums
        count = Counter(nums)
        has_duplicates = any(val > 1 for val in count.values())
        return has_duplicates
        