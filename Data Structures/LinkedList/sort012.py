# Definition of singly linked list:
# class ListNode:
#     def __init__(self, x=0, next=None):
#         self.data = x
#         self.next = next

class Solution:
    def sortList(self, head):
        """
            :type head: Optional[ListNode]
            :rtype: Optional[ListNode]
        """
        if head is None:
            return head

        zeroHead = ListNode(0)
        oneHead = ListNode(1)
        twoHead = ListNode(2)
        
        temp = head

        zeroTemp = zeroHead
        oneTemp = oneHead
        twoTemp = twoHead

        while temp is not None:

            if temp.data == 0:
                zeroTemp.next = ListNode(0)
                zeroTemp = zeroTemp.next

            elif temp.data == 1:
                oneTemp.next = ListNode(1)
                oneTemp = oneTemp.next
            
            else:
                twoTemp.next = ListNode(2)
                twoTemp = twoTemp.next
            
            temp = temp.next
            
        if oneHead.next is not None:
            zeroTemp.next = oneHead.next
            oneTemp.next = twoHead.next
        else:
            zeroTemp.next = twoHead.next

        return zeroHead.next
