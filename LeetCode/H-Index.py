H-Index LeetCode 274

class Solution:
    def hIndex(self, citations: list[int]) -> int:
        k=list(reversed(sorted(citations)))
        hindex=0
        for i in range(len(citations)-1,-1,-1):
            if i<k[i]:
                hindex=max(hindex,i+1)
        return hindex
