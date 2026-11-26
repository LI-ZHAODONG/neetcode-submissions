class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = defaultdict(list)
        ori = strs.copy()
        for i in range (len(strs)):
            strs[i] = list(strs[i])
            strs[i] = ''.join(sorted(strs[i]))
            dic[strs[i]].append(ori[i])
        return list(dic.values())
