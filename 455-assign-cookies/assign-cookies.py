class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        n=len(g)
        m=len(s)
        l,r=0,0
        g.sort(),s.sort()
        count=0
        while l<n and r<m:
            if g[l]<=s[r]:
                count+=1
                l+=1
            r+=1
        return count
