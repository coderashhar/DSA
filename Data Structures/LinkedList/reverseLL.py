# Definition of singly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head):
        if head is None or head.next is None:
            return head
        
        temp = head
        temp2 = temp3 = temp.next
        temp.next = None

        while temp2 is not None:
            temp3 = temp3.next
            temp2.next = temp
            temp = temp2
            if temp3 is None:
                head = temp2
                return head
            temp2 = temp3
            



        
        