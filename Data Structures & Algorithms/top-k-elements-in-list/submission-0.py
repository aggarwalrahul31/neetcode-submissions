import numpy as np
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        sorted_counter = counter.most_common()
        sorted_dict = dict(sorted_counter)
        return(list(sorted_dict.keys())[:k])

        