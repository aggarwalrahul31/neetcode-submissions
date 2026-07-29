import numpy as np
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)

        # arr = []
        # for num, cnt in count.items():
        #     arr.append([cnt, num])
        # arr.sort()
        # Sort by value in ascending order
        sorted_dict = dict(sorted(count.items(), key=lambda item: item[1]))
        
        # print(sorted_dict)
        # Output: {'banana': 1, 'apple': 3, 'cherry': 12}

        res = []
        while len(res) < k:
            # res.append(arr.pop()[1])
            res.append(sorted_dict.popitem()[0])
        return res

        