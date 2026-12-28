# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    # O(n)
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head
        
        # actually reverses it 
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        return prev
