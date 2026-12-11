# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        res=[]
        def height(node):
            if node==None:
                return 0
            return 1+max(height(node.left),height(node.right))
        def getLevel(node,level,arr):
            if node==None:
                return
            if level==1:
                arr.append(node.val)
                return
            getLevel(node.left,level-1,arr)
            getLevel(node.right,level-1,arr)
        h=height(root)
        for i in range(1,h+1):
            arr=[]
            getLevel(root,i,arr)
            res.append(arr)
        return res