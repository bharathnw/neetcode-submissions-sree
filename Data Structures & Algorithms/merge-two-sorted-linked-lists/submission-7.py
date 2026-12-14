# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        dummy = curr = ListNode()

        curr1 = list1
        curr2 = list2

        while curr1 and curr2:
            next_1 = curr1.next
            next_2 = curr2.next
            if curr1.val < curr2.val:
                curr.next = curr1
                curr1 = next_1
            else:
                curr.next = curr2
                curr2 = next_2
            curr = curr.next
        
        if curr1:
            curr.next = curr1
        if curr2:
            curr.next = curr2
        
        return dummy.next
        