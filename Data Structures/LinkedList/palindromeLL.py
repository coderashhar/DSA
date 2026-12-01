# Definition of singly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def findMiddle(self, head):
        s = f = head

        while f is not None and f.next is not None:
            s = s.next
            f = f.next.next
        
        if f is None:
            return s
        else:
            return s.next

    def reverseList(self, head):
        if head.next is None:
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

    def isPalindrome(self, head):
        if not head or head.next is None:
            return True

        mid = self.findMiddle(head)
        midRevHead = self.reverseList(mid)

        while midRevHead is not None:
            if head.val != midRevHead.val:
                return False
            head, midRevHead = head.next, midRevHead.next

        return True


