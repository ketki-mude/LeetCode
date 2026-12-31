# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        
        #find mid

        slow=head
        fast=head

        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        
        list2=slow.next
        
        slow.next=None



        #reverse 2nd half

        next_node= None
        prev=None
        current_node=list2
        
        while current_node:
            next_node=current_node.next
            current_node.next=prev
            prev=current_node
            current_node=next_node
    
       

        #merge list

        list1=head
        list2=prev
        current1=None
        current2=None

        while list1 and list2:

            current1=list1.next
            list1.next=list2
            current2=list2.next

            list2.next=current1

            list1=current1
            list2=current2

            
        
        return head







            






     