# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def splitBST(self, root: Optional[TreeNode], target: int) -> List[Optional[TreeNode]]:
        def tree(root,minVal,maxVal):
            if not root:
                return None
            t=TreeNode(root.val)
            if root.val<=minVal:  
                return tree(root.right,minVal,maxVal)
            elif root.val>maxVal:
                return tree(root.left,minVal,maxVal)
            else:
                t.left = tree(root.left,minVal,maxVal)
                t.right = tree(root.right,minVal,maxVal)
                return t
        ans=[]
        ans.append(tree(root,-float("inf"),target))  
        ans.append(tree(root,target,float("inf")))  
        return ans