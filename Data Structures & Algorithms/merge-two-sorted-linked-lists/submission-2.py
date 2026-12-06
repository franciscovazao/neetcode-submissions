# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None:
            return list2
        elif list2 is None:
            return list1
        if list1.val>=list2.val:
            head = list2
            nex= list1
        else:
            head =list1
            nex=list2

        current=head
        while current.next is not None:
            tmpvar=current.next

            if tmpvar.val>nex.val:
                current.next=nex
                current = nex
                nex = tmpvar
            else:
                current=tmpvar
        
        current.next = nex 

        return head




