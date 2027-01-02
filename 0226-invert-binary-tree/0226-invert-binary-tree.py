# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        
        def invertrecursion(root):

            if not root:
                return

            invertrecursion(root.left)
            invertrecursion(root.right)

            #swap logic  
            temp=root.left
            root.left=root.right
            root.right=temp


        invertrecursion(root)
        return root


        

        

  



        
        