class Solution:
    def isDecomposable(self, s: str) -> bool:
        flag=0
        left=0
        right=0
        while right<len(s):
            if s[left]==s[right]:
                right+=1
            else:
                count=right-left
                if count%3 not in (0,2):
                    return(False)
                elif count%3==2:
                    flag+=1
                left=right
        count=right-left
        if count%3 not in (0,2):
            return(False)
        elif count%3==2:
            flag+=1
        return(flag==1)