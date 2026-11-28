# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


'''
so by looking i am getting an idea that i have to invert a binary tree:
making left -> right and right -> left

for each node which has leaf nodes:


have to make it recursive like --> each node



def call(node):

if node == None:
    return

left = node->right
node->right = node->left
node -> left = left

call(node->right)
call(node->left)



def call(node):

if node == None:
    return node

left = node->right
node->right = call(node->left)
node -> left = call(left)


return node




'''

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        if root == None:
            return root
        
        left = root.right
        root.right = self.invertTree(root.left)
        root.left = self.invertTree(left)

        return root
        


        