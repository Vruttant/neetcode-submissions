class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        cache = dict()
        for string in strs:
            bit_array = [0] * 26
            for ch in string:
                bit_array[ord(ch) - 97] += 1
            

            bit_array = tuple(bit_array)
            if bit_array in cache:
                cache[bit_array].append(string)
            else:
                cache[bit_array] = [string]
        
        return list(cache.values())