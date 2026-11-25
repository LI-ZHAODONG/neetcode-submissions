class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_hash = {}
        t_hash = {}
        s_list = list(s)
        t_list = list(t)

        if len(s_list) != len(t_list):
            return False

        for i in range(len(s_list)):
            if s_list[i] not in s_hash:
                s_hash[s_list[i]] = 1
            else: s_hash[s_list[i]] += 1
            if t_list[i] not in t_hash:
                t_hash[t_list[i]] = 1
            else: t_hash[t_list[i]] += 1

        if s_hash == t_hash:
            return True
        else: return False