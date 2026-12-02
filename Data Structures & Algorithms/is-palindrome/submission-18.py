class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        sl = list(s.lower())
        for i in range (len(sl)-1, -1, -1):
            if sl[i].isalpha() == False and sl[i].isdigit() == False:
                sl.pop(i)
        if sl[::-1] == sl:

            return True
        else:
            print(sl)
            print(sl[::-1])
            return False
        