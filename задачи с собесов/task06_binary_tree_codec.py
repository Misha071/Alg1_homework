from typing import Optional


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: Optional["TreeNode"] = None,
        right: Optional["TreeNode"] = None,
    ):
        self.val = val
        self.left = left
        self.right = right


class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        tokens = []
        stack = [root]
        while stack:
            node = stack.pop()
            if node is None:
                tokens.append("#")
            else:
                tokens.append(str(node.val))
                stack.append(node.right)
                stack.append(node.left)
        return ",".join(tokens)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        stack = []
        for token in reversed(data.split(",")):
            if token == "#":
                stack.append(None)
                continue
            if len(stack) < 2:
                raise ValueError("В записи дерева не хватает поддеревьев")
            node = TreeNode(int(token))
            node.left = stack.pop()
            node.right = stack.pop()
            stack.append(node)

        if len(stack) != 1:
            raise ValueError("В записи дерева есть лишние поддеревья")
        return stack[0]
