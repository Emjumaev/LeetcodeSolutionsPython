# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getAllElements(self, root1: TreeNode | None, root2: TreeNode | None) -> list[int]:
        inorder1 = self.inorder(root1, [])
        inorder2 = self.inorder(root2, [])

        res = []
        i, j = 0, 0
        while(i < len(inorder1) and j < len(inorder2)):
            if inorder1[i] < inorder2[j]:
                res.append(inorder1[i])
                i += 1
            else:
                res.append(inorder2[j])
                j += 1

        res.extend(inorder1[i:])
        res.extend(inorder2[j:])

        return res

    def inorder(self, root: TreeNode | None, arr: list[int]) -> list[int]:
        if root == None:
            return arr

        self.inorder(root.left, arr)
        arr.append(root.val)
        self.inorder(root.right, arr)

        return arr
