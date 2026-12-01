# Definition of singly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head, tail):
        if head is None or head.next is None:
            return head
        
        temp = head
        temp2 = temp3 = temp.next
        temp.next = None

        while temp2 != tail:
            temp3 = temp3.next
            temp2.next = temp
            temp = temp2
            temp2 = temp3
        
        temp2.next = temp
            
    def reverseKGroup(self, head, k):
        if k == 1:
            return head
        
        count = 1
        idx = []
        temp = head
        start = end = None
        notRev = None

        while temp is not None:
            if count == 1:
                start = temp
                notRev = start

            if count == k:
                end = temp
                idx.append((start, end))
                count = 0
                notRev = None
            
            temp = temp.next
            count += 1
        
        head = idx[0][1]
        
        for i in range(0, len(idx)):          
            self.reverseList(idx[i][0], idx[i][1])

        if len(idx) == 1:
            idx[0][0].next = notRev
            return head


        for i in range(0, len(idx)-1):
            if i+1 >= len(idx):
                break
            idx[i][0].next = idx[i+1][1]

        idx[len(idx)-1][0].next = notRev

        return head




