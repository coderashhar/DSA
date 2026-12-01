# Definition of singly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def getIntersectionNode(self, headA, headB):
        if headA is None or headB is None:
            return None
        
        p1, p2 = headA, headB

        while p1 != p2:
            p1, p2 = p1.next, p2.next

            if p1 == p2:
                return p1

            if p1 is None:
                p1 = headB
            if p2 is None:
                p2 = headA

        return p1