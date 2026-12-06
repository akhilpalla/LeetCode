# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#Cracking Faang
class Solution:
    def str2tree(self, s: str) -> Optional[TreeNode]:
        if not s:
            return None
        
        st = []
        i = 0

        while i < len(s):
            curr = s[i]
            if curr.isdigit():
                val = 0
                while i < len(s) and s[i].isdigit():
                    val = val*10+int(s[i])
                    i+=1
                i-=1
                st.append(TreeNode(val))
            #ask interview for negative
            elif curr == "-":
                i+=1
                val = 0
                while i < len(s) and s[i].isdigit():
                    val = val*10 + int(s[i])
                    i+=1
                i-=1
                st.append(TreeNode(-val))
            elif curr == ")":
                top = st.pop()

                if st[-1].left is None:
                    st[-1].left = top
                else:
                    st[-1].right = top

            i+=1
        return st[-1]

        
# T = S = N
# S worst case is swkeed tree