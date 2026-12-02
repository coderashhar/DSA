# Definition of singly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1, list2):
        head1 = list1
        head2 = list2

        if head1 is None and head2 is None:
            return None
        if head1 is None:
            return head2
        if head2 is None:
            return head1
        
        head3 = ListNode(0)

        temp1 = head1
        temp2 = head2
        temp3 = head3

        while temp1 and temp2:
            if temp1.val <= temp2.val:
                temp3.next = ListNode(temp1.val)
                temp3 = temp3.next
                temp1 = temp1.next
            else:
                temp3.next = ListNode(temp2.val)
                temp3 = temp3.next
                temp2 = temp2.next
        
        if not temp1:
            temp3.next = temp2
            return head3.next
        else:
            temp3.next = temp1
            return head3.next
