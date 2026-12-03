# Definition of singly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def findMid(self, head):
        if not head or not head.next:
            return head

        slow = head 
        fast = head 

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        return slow

    def merge(self, head1, head2):
        sortedL = ListNode(0)
        temp = sortedL

        while head1 and head2:
            if head1.val <= head2.val:
                temp.next = head1
                head1 = head1.next
            else:
                temp.next = head2
                head2 = head2.next
            
            temp = temp.next
        
        temp.next = head1 if head1 else head2

        return sortedL.next
        

    def sortList(self, head):
        if not head or not head.next:
            return head 
        
        mid = self.findMid(head)
        rightHead = mid.next
        mid.next = None

        leftSorted = self.sortList(head)
        rightSorted = self.sortList(rightHead)

        return self.merge(leftSorted, rightSorted)
            

