# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        #count linked list
        count=0
        current=head

        while current:
            count+=1
            current=current.next

        #SUBSTARCT count from nth node
        remove_nth_node= count-n

        if remove_nth_node == 0:
            return head.next

        #remove nth node
        current_node=head
        for i in range(remove_nth_node-1):
    
            current_node=current_node.next 

        if current_node.next is not None:
            current_node.next=current_node.next.next

        return head


        