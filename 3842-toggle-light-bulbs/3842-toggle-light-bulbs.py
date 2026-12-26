class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans=[]
        freq_bulb=Counter(bulbs)
        for k,v in freq_bulb.items():
            if v%2==1:
                ans.append(k)
        return sorted(ans)              