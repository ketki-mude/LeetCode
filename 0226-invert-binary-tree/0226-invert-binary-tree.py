# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        
        if not root:
            return None

        node=deque()

        node.append(root)

        while node:

            element=node.popleft()
               
            temp=element.left
            element.left=element.right
            element.right=temp

            if element.left:
                node.append(element.left)
            if element.right:
                node.append(element.right)

        return root



        
        