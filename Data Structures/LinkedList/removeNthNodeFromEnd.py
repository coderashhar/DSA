# Definition for Singly Linked List
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head, n):
        if head.next is None:
            return None
        
        temp = head
        temp2 = head

        cnt = 1

        while temp.next is not None:
            temp = temp.next 
            cnt += 1
        
        n = cnt - n 

        if n == 0:
            head = head.next 
            return head

        while n > 1:
            temp2 = temp2.next
            n -= 1
        
        if temp2.next.next is None:
            temp2.next = None
            return head

        temp3 = temp2.next.next
        temp2.next.next = None
        temp2.next = temp3

        return head



