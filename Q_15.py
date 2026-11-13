def practical_15():
    """Demonstrate first-order unification and one resolution step."""
    def is_variable(term):
        return isinstance(term, str) and term.islower()

    def apply_substitution(term, subst):
        while isinstance(term, str) and term in subst:
            term = subst[term]
        return term

    def occurs(variable, term, subst):
        term = apply_substitution(term, subst)
        return variable == term

    def unify(x, y, subst=None):
        if subst is None:
            subst = {}
        x = apply_substitution(x, subst)
        y = apply_substitution(y, subst)

        if x == y:
            return subst
        if is_variable(x):
            if occurs(x, y, subst):
                return None
            subst[x] = y
            return subst
        if is_variable(y):
            if occurs(y, x, subst):
                return None
            subst[y] = x
            return subst

        # Compound terms are represented as tuples: ("f", arg1, arg2, ...)
        if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
            if x[0] != y[0]:
                return None
            for a, b in zip(x[1:], y[1:]):
                subst = unify(a, b, subst)
                if subst is None:
                    return None
            return subst
        return None

    # Example: P(x) and P(A) unify with x = A.
    substitution = unify(("P", "x"), ("P", "A"))
    print("Unification example: P(x) with P(A)")
    print("MGU:", substitution)

    # Resolution example:
    # 1. P(x) OR Q(x)
    # 2. NOT P(A)
    # Resolvent: Q(A)
    theta = unify("x", "A")
    if theta is not None:
        print("\nResolution:")
        print("(P(x) OR Q(x))")
        print("(NOT P(A))")
        print("Substitution:", theta)
        print("Resolvent: Q(A)")
        print("If the knowledge base also contains NOT Q(A), the empty clause is derived.")
practical_15()