class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        parsed = {}
        for i in range(len(strs)):
            sorted_str = "".join(sorted(strs[i])) 
            if sorted_str in parsed:
                parsed[sorted_str].append(strs[i])
            else:
                parsed[sorted_str] = [strs[i]]
        return list(parsed.values())