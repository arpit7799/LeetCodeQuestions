class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        ans = []

        def preorder(node):
            if node is None:
                return

            ans.append(node.val)
            preorder(node.left)
            preorder(node.right)

        preorder(root)
        return ans