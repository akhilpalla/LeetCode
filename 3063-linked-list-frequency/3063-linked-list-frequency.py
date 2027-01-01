# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def frequenciesOfElements(self, head: Optional[ListNode]) -> Optional[ListNode]:
        arr = []
        n = head
        while n is not None:
            arr.append(n.val)
            n=n.next
        c = Counter(arr)
        fakehead=ListNode()
        n = fakehead
        for v in c.values():
            n.next = ListNode(val=v)
            n=n.next
        return fakehead.next