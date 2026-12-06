# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        if head is None:
            return head

        current = head.next
        head.next=None
    

        while current is not None:
            tmpvar=current.next
            current.next=head
            head=current
            current=tmpvar

        return head
