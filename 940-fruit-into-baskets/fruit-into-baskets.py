class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        left=0
        right=0
        dicty=dict()
        maxi=0
        while right<len(fruits):
            dicty[fruits[right]]=dicty.get(fruits[right],0)+1
            if len(dicty)>2:
                dicty[fruits[left]]-=1
                if dicty[fruits[left]]==0:
                    del dicty[fruits[left]]
                left+=1
            elif len(dicty)<=2:
                maxi=max(maxi,right-left+1)
            right+=1
        return maxi
