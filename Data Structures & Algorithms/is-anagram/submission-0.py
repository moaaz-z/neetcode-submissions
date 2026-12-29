class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict1={}
        dict2={}
        if(len(s)<len(t) or len(s)>len(t)):
            return False
        for c in s:
            dict1[c]=dict1.get(c,0)+1
        for c in t:
            dict2[c]=dict2.get(c,0)+1
        if dict1 != dict2:
            return False
        return True