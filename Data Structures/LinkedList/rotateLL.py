# Definition of singly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def count(self, head):
        cnt = 0
        temp = head 
        while temp is not None:
            cnt += 1
            temp = temp.next
        return cnt


    def rotateRight(self, head, k):
        n = self.count(head)
        
        if k == 0:
            return head 
        if not head or not head.next:
            return head

        k = k % n

        if k == 0:
            return head 
        if not head or not head.next:
            return head

        h = n - k + 1

        temp = temp2 = tail = head

        while h > 1:
            if h == 2:
                tail = temp
            temp = temp.next
            h -= 1

        tail.next = None
        temp2 = temp

        while temp.next is not None:
            temp = temp.next

        temp.next = head
        head = temp2
        return head