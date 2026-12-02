# Definiton of singly Linked List
# class ListNode:
#     def __init__(self, val=0, next=None, child=None):
#         self.val = val
#         self.next = next
#         self.child = child

class Solution:
    def merge(self, head1, head2):
        head3 = ListNode(0)
        temp3 = head3

        while head1 and head2:
            if head1.val <= head2.val:
                temp3.child = head1
                head1 = head1.child
            else:
                temp3.child = head2
                head2 = head2.child
            temp3 = temp3.child
        if head1:
            temp3.child = head1
        else:
            temp3.child = head2

        return head3.child

    def flatten(self, head):
        if head is None:
            return None
        if head.child is None:
            return head
        
        dummyH = ListNode(0)
        temp = dummyH

        while head:
            temp.next = head
            head = head.child
            temp = temp.next

        return dummyH.next

    def flattenLinkedList(self, head):
        if head is None:
            return None

        if head.next is None:
            tempH = ListNode(0)
            temp = tempH
            while head:
                temp.next = head 
                head = head.child 
                temp = temp.next
            return tempH.next
        
        while head and head.next:
            dummy = head.next.next
            head.next.next = None

            mergedHead = self.merge(head, head.next)
            mergedHead.next = dummy
            head = mergedHead
        
        mergedHead = self.flatten(mergedHead)

        return mergedHead





        

                
        
            
        