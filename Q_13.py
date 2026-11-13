def practical_13():
    """Blocks World: validate on, clear, and on_table predicates."""
    blocks = {"A": "table", "B": "A", "C": "table"}

    def validate(state):
        names = set(state)
        supports = []

        for block, support in state.items():
            if support != "table":
                if support not in names or support == block:
                    return False, f"Invalid support for block {block}."
                supports.append(support)

        # A block can support at most one block.
        if len(supports) != len(set(supports)):
            return False, "A block cannot have more than one block on it."

        # Detect cycles.
        for block in names:
            seen = set()
            current = block
            while state[current] != "table":
                if current in seen:
                    return False, "Cycle detected in stacking arrangement."
                seen.add(current)
                current = state[current]

        return True, "Valid stacking state."

    valid, message = validate(blocks)
    print("State:", blocks)
    print(message)

    if valid:
        clear = set(blocks) - set(blocks.values())
        on_table = [b for b, s in blocks.items() if s == "table"]
        on = [(b, s) for b, s in blocks.items() if s != "table"]
        print("on:", on)
        print("clear:", sorted(clear))
        print("on_table:", sorted(on_table))


# Run the function
practical_13()
