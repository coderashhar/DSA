# Definition for Singly Linked List
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def middleOfLinkedList(self, head):
        s = f = head

        while f is not None and f.next is not None:
            s = s.next
            f = f.next.next
        
        return s 

        