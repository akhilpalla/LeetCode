# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findDistance(self, root: Optional[TreeNode], p: int, q: int) -> int:
        
        def bfs(root, target, parent):
            q = deque()
            q.append((root, 0))
            visited = set()
            visited.add(root)
            while q:
                node, level = q.popleft()
                if node == target:
                    return level
                if node.left and node.left not in visited:
                    visited.add(node.left)
                    q.append((node.left, level + 1))
                if node.right and node.right not in visited:
                    visited.add(node.right)
                    q.append((node.right, level + 1))
                if node in parent and parent[node] not in visited:
                    visited.add(parent[node])
                    q.append((parent[node], level + 1))
            return -1


        def find_parent(root, parent, p, q, pq):
            if not root:
                return
            if root.val == p:
                pq[p] = root
            if root.val == q:
                pq[q] = root

            if root.left:
                parent[root.left] = root
                find_parent(root.left, parent, p, q, pq)
            if root.right:
                parent[root.right] = root
                find_parent(root.right, parent, p, q, pq)

        parent = {}
        pq = {p: None, q: None}
        
        find_parent(root, parent, p, q, pq)
        return bfs(pq[p], pq[q], parent)
        


        