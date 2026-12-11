def height(root):
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))


def is_balanced(root):
    def check(node):
        # возвращает (высота, сбалансировано ли поддерево)
        if node is None:
            return 0, True
        lh, lok = check(node.left)
        rh, rok = check(node.right)
        return 1 + max(lh, rh), lok and rok and abs(lh - rh) <= 1
    return check(root)[1]
