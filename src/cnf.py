
"""
Chomsky Normal Form Conversion

Transforms Penn Treebank parse trees into CNF
before PCFG grammar induction.
"""

from nltk.tree import Tree


def convert_tree_to_cnf(tree):
    """
    Convert one constituency tree into CNF.

    Unary chains are collapsed and longer productions
    are binarized.
    """

    cnf_tree = tree.copy(deep=True)

    # Collapse unary chains.
    cnf_tree.collapse_unary(
        collapsePOS=False,
        collapseRoot=True
    )

    # Binarize productions using right factoring.
    cnf_tree.chomsky_normal_form(
        factor="right",
        horzMarkov=2
    )

    return cnf_tree


def convert_trees_to_cnf(trees):
    """
    Convert a collection of parse trees into CNF.
    """

    converted_trees = []

    for tree in trees:
        converted_trees.append(convert_tree_to_cnf(tree))

    return converted_trees


def validate_cnf_tree(tree):
    """
    Validate CNF structure.

    Allowed:
    A -> B C
    A -> terminal
    """

    errors = []

    for production in tree.productions():

        rhs = production.rhs()

        if len(rhs) == 1:
            if not isinstance(rhs[0], str):
                errors.append(production)

        elif len(rhs) == 2:
            if not all(
                hasattr(symbol, "symbol")
                for symbol in rhs
            ):
                errors.append(production)

        else:
            errors.append(production)

    return errors


if __name__ == "__main__":
    from data_loader import load_treebank

    trees = load_treebank()

    sample = convert_tree_to_cnf(trees[0])

    print("\nOriginal tree: - cnf.py:89")
    print(trees[0])

    print("\nConverted CNF tree: - cnf.py:92")
    print(sample)

    errors = validate_cnf_tree(sample)

    if errors:
        print("\nCNF validation errors: - cnf.py:98", errors)
    else:
        print("\nCNF validation successful! - cnf.py:100")
