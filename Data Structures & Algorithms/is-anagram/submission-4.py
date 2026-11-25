class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_List = sorted(list(s))
        t_List = sorted(list(t))
        for i in range(len(s_List)):
            if s_List[i] != t_List[i]:
                return False
            elif len(s_List) != len(t_List):
                return False
        return True