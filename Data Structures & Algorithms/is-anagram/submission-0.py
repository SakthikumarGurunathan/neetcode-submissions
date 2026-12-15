class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        mapS={}
        mapT={}

        for i,x in enumerate(s):
            if x not in mapS:
                mapS[x]=1
            else:
                mapS[x]+=1
        
        for i,x in enumerate(t):
            if x not in mapT:
                mapT[x]=1
            else:
                mapT[x]+=1

        if mapS == mapT:
            return True
        else:
            return False