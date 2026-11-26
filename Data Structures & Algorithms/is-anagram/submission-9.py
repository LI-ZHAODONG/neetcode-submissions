class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dic = {}
        t_dic = {}
        sl = list(s)
        tl = list(t)
        if len(sl) != len(tl):
            return False
        for i in range (len(sl)):
            if sl[i] not in s_dic:
                s_dic[sl[i]] = 1
            else: s_dic[sl[i]] += 1
            if tl[i] not in t_dic:
                t_dic[tl[i]] = 1
            else: t_dic[tl[i]] += 1
        if s_dic == t_dic:
            return True
        else: return False
