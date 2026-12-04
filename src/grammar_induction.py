
from collections import Counter, defaultdict
from nltk import Nonterminal, induce_pcfg


def extract_productions(trees):
    productions = []
    for tree in trees:
        productions.extend(tree.productions())
    return productions


def calculate_rule_probabilities(productions):
    production_counts = Counter(productions)
    lhs_counts = defaultdict(int)

    for production, count in production_counts.items():
        lhs_counts[production.lhs()] += count

    probabilities = {
        production: count / lhs_counts[production.lhs()]
        for production, count in production_counts.items()
    }

    return production_counts, probabilities


def induce_grammar(trees):
    if not trees:
        raise ValueError("No training trees provided.")

    productions = extract_productions(trees)

    if not productions:
        raise ValueError("No grammar productions found.")

    start_symbol = Nonterminal(trees[0].label())

    grammar = induce_pcfg(start_symbol, productions)

    production_counts, probabilities = calculate_rule_probabilities(
        productions
    )

    return grammar, production_counts, probabilities


def display_grammar(grammar, production_counts, probabilities, limit=20):
    print("\nINDUCED PCFG - grammar_induction.py:49")
    print("= - grammar_induction.py:50" * 60)

    for production in grammar.productions()[:limit]:
        print(production)

    print("\nPRODUCTION PROBABILITY ANALYSIS - grammar_induction.py:55")
    print("= - grammar_induction.py:56" * 60)

    for production, count in list(production_counts.items())[:limit]:
        print(
            f"{production} | Count: {count} | "
            f"Probability: {probabilities[production]:.6f}"
        )

    print("\nTotal unique productions: - grammar_induction.py:64", len(production_counts))


if __name__ == "__main__":
    import sys
    import os

    sys.path.insert(
        0, os.path.dirname(os.path.abspath(__file__))
    )

    from data_loader import load_treebank
    from cnf import convert_trees_to_cnf

    trees = load_treebank()
    cnf_trees = convert_trees_to_cnf(trees)

    grammar, counts, probabilities = induce_grammar(cnf_trees)
    display_grammar(grammar, counts, probabilities)
