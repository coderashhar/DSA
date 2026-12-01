# Definition of singly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head):
        if head is None:
            return False
        
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return (True, fast)

        return (False, fast)
    
    def findStartingPoint(self, head):
        cycle, fast = self.hasCycle(head)

        if not cycle:
            return None
        
        slow = head 

        while slow != fast:
            slow = slow.next
            fast = fast.next 
        
        return slow