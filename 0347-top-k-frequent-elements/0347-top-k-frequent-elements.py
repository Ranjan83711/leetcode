class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq={}
        for i in nums:
            if i not in freq:
                freq[i]=1
            else:
                freq[i]+=1
        lst=[]
        val=sorted(freq.values(),reverse=True)[:k]
        for i in val:
            for j in freq:
                if freq[j]==i and j not in lst:
                    lst.append(j)
        return lst


            

