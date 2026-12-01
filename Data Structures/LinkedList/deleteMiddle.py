# Definition of singly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def findMiddle(self, head):
        s = f = prev = head

        while f is not None and f.next is not None:
            prev = s
            s = s.next
            f = f.next.next
        
        return (prev, s)


    def deleteMiddle(self, head):
        if head.next is None:
            return None
        
        prev, mid = self.findMiddle(head)

        prev.next = mid.next
        mid.next = None

        return head
