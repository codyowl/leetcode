# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        # the core idea is to traverse through all the nodes of the binary tree and append the traversed path when the node is a leaf, how are we determining the leaf node ? -> a node which does have any child to its left or right will determine that status so if not node.left and node.right -> leaf node
        result = list()
        #recursive function
        def dfs(node, path):
            # for empty tree
            if not node:
                return 
            
            # getting the current node and treat that as path
            if path:
                # forming the return structure "1->2-5"
                current_path = path + '->' + str(node.val)
            else:
                #taking the current node value and treat that as current path
                current_path = str(node.val)

            # determining the leaf node
            if not node.left and not node.right:
                result.append(current_path)
                return

            # passing value here we are ensuring path values got passed
            dfs(node.left, current_path)
            dfs(node.right, current_path)
        # for initial iteration to begin
        dfs(root, "")
        return result