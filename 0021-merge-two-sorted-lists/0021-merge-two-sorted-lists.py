# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1, list2):

        dummy = ListNode(0)
        current = dummy

        left = list1
        right = list2

        while left and right:

            if left.val <= right.val:
                current.next=left
                left=left.next
                pass

            else:
                current.next=right
                right=right.next
                pass

            current=current.next

        if left:
            current.next = left
        else:
            current.next = right



        return dummy.next