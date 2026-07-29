class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped_anagrams = {}
        sorted_strs = [''.join(sorted(x)) for x in strs]
        print(sorted_strs)
        for i in range(len(sorted_strs)):
            # print(i)
            # sorted_strs[i]
            # print(grouped_anagrams.keys())
            # print(sorted_strs[i])
            if sorted_strs[i] in grouped_anagrams.keys():
                print(grouped_anagrams[sorted_strs[i]])
                grouped_anagrams[sorted_strs[i]].append(strs[i])
            else:
                # print(strs[i])
                grouped_anagrams[str(sorted_strs[i])] = [strs[i]]
                # print(grouped_anagrams[sorted_strs[i]])
                
                # print(grouped_anagrams)
        return (list(grouped_anagrams.values()))