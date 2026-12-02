class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        hash_map = {}

        for ele in strs:
            temp = ''.join(sorted(ele))

            if temp in hash_map:
                hash_map[temp].append(ele)
            else:
                hash_map[temp] = [ele]

        return [i for i in hash_map.values()]





        