def practical_16():
    """Semantic network represented as a dictionary; infer by forward chaining."""
    network = {
        "Sparrow": [("is_a", "Bird")],
        "Bird": [("is_a", "Animal"), ("can", "move")],
        "Animal": [("is_a", "LivingThing")]
    }
    facts = {("Sparrow", "is_a", "Bird")}

    changed = True
    while changed:
        changed = False
        for subject, relation, obj in list(facts):
            for rel2, obj2 in network.get(obj, []):
                inferred = (obj, rel2, obj2)
                if inferred not in facts:
                    facts.add(inferred)
                    changed = True
            # Inheritance: if subject is a kind of obj, inherit obj's properties.
            for rel2, obj2 in network.get(obj, []):
                if rel2 != "is_a":
                    inferred = (subject, rel2, obj2)
                    if inferred not in facts:
                        facts.add(inferred)
                        changed = True

    print("Inferred knowledge:")
    for fact in sorted(facts):
        print(fact)
practical_16()