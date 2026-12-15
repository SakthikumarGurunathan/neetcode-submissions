class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        topK={}
        topKelement=[]
        initial=1
        for i,x in enumerate(nums):
            if x in topK:
                topK[x]+=1
            else:
                topK[x]=1
        res = sorted(topK, key=topK.get, reverse=True)
        for i in range(k):
             topKelement.append(res[i])
        return topKelement 