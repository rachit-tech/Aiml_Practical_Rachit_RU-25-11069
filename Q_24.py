def practical_24():
    """Alpha-Beta pruning on a binary game tree with eight leaf values."""
    tree = [3, 5, 6, 9, 1, 2, 0, -1]
    visited = 0

    def alpha_beta(depth, index, maximizing, alpha, beta):
        nonlocal visited
        if depth == 3:
            visited += 1
            return tree[index]

        if maximizing:
            value = -float("inf")
            for child in range(2):
                value = max(
                    value,
                    alpha_beta(depth + 1, index * 2 + child,
                               False, alpha, beta)
                )
                alpha = max(alpha, value)
                if alpha >= beta:
                    break
            return value
        else:
            value = float("inf")
            for child in range(2):
                value = min(
                    value,
                    alpha_beta(depth + 1, index * 2 + child,
                               True, alpha, beta)
                )
                beta = min(beta, value)
                if alpha >= beta:
                    break
            return value

    result = alpha_beta(0, 0, True, -float("inf"), float("inf"))
    print("Leaf values:", tree)
    print("Optimal minimax value:", result)
    print("Leaf nodes evaluated with alpha-beta pruning:", visited)
    print("Total leaf nodes without pruning:", len(tree))
practical_24()
