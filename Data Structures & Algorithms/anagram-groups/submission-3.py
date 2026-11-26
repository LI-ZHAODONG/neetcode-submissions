class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = defaultdict(list)
        for i in strs:
            alal = [0] * 26
            for v in i: 
                alal[ord(v) - ord('a')] += 1
            dic[tuple(alal)].append(i)
        return list(dic.values())