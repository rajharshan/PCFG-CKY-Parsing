
import math
import os
import sys

from nltk import Nonterminal
from nltk.tree import Tree


class ProbabilisticCKYParser:

    def __init__(self, grammar):
        self.grammar = grammar
        self.lexical_rules = {}
        self.binary_rules = {}

        self._prepare_grammar()

    def _prepare_grammar(self):
        """
        Separate grammar productions into lexical and binary rules.
        """

        for production in self.grammar.productions():

            lhs = production.lhs()
            rhs = production.rhs()
            probability = production.prob()

            # Lexical rule: A -> 'word'
            if len(rhs) == 1 and isinstance(rhs[0], str):

                word = rhs[0].lower()

                self.lexical_rules.setdefault(
                    word, []
                ).append((lhs, probability))

            # Binary rule: A -> B C
            elif (
                len(rhs) == 2
                and all(isinstance(symbol, Nonterminal) for symbol in rhs)
            ):

                left, right = rhs

                self.binary_rules.setdefault(
                    (left, right), []
                ).append((lhs, probability))

    def parse(self, sentence):
        """
        Parse a sentence using probabilistic CKY.

        Returns:
            predicted_tree: Best parse tree or None
            probability: Probability of the best parse
        """

        words = sentence.split()

        if not words:
            return None, 0.0

        n = len(words)

        # CKY chart
        chart = [
            [dict() for _ in range(n + 1)]
            for _ in range(n)
        ]

        # Step 1: Initialize lexical entries
        for i, word in enumerate(words):

            candidates = self.lexical_rules.get(word.lower(), [])

            for lhs, probability in candidates:

                if probability > 0:

                    chart[i][i + 1][lhs] = (
                        math.log(probability),
                        ("LEX", word)
                    )

        # Step 2: Fill chart using binary productions
        for span in range(2, n + 1):

            for start in range(n - span + 1):

                end = start + span

                for split in range(start + 1, end):

                    left_cell = chart[start][split]
                    right_cell = chart[split][end]

                    for left_nt, (left_score, _) in left_cell.items():

                        for right_nt, (right_score, _) in right_cell.items():

                            rules = self.binary_rules.get(
                                (left_nt, right_nt), []
                            )

                            for lhs, rule_probability in rules:

                                if rule_probability <= 0:
                                    continue

                                score = (
                                    math.log(rule_probability)
                                    + left_score
                                    + right_score
                                )

                                current = chart[start][end].get(lhs)

                                if current is None or score > current[0]:

                                    chart[start][end][lhs] = (
                                        score,
                                        (
                                            "BINARY",
                                            split,
                                            left_nt,
                                            right_nt
                                        )
                                    )

        # Step 3: Check the start symbol
        start_symbol = self.grammar.start()

        if start_symbol not in chart[0][n]:
            return None, 0.0

        log_probability = chart[0][n][start_symbol][0]

        # Step 4: Reconstruct the best parse tree
        predicted_tree = self._build_tree(
            chart, 0, n, start_symbol
        )

        probability = math.exp(log_probability)

        return predicted_tree, probability

    def _build_tree(self, chart, start, end, symbol):
        """
        Reconstruct the parse tree using backpointers.
        """

        score, backpointer = chart[start][end][symbol]

        # Lexical production
        if backpointer[0] == "LEX":

            word = backpointer[1]

            return Tree(
                str(symbol),
                [word]
            )

        # Binary production
        _, split, left_nt, right_nt = backpointer

        left_tree = self._build_tree(
            chart, start, split, left_nt
        )

        right_tree = self._build_tree(
            chart, split, end, right_nt
        )

        return Tree(
            str(symbol),
            [left_tree, right_tree]
        )


# --------------------------------------------------
# TEST THE PROBABILISTIC CKY PARSER
# --------------------------------------------------

if __name__ == "__main__":

    sys.path.insert(
        0,
        os.path.dirname(os.path.abspath(__file__))
    )

    from data_loader import load_treebank
    from cnf import convert_trees_to_cnf
    from grammar_induction import induce_grammar

    print("Loading Penn Treebank... - cky_parser.py:198")

    trees = load_treebank()

    print("\nPreparing training dataset... - cky_parser.py:202")

    # Use a small dataset for initial testing
    cnf_trees = convert_trees_to_cnf(trees[:100])

    print("Inducing PCFG grammar... - cky_parser.py:207")

    grammar, counts, probabilities = induce_grammar(cnf_trees)

    print("Initializing CKY parser... - cky_parser.py:211")

    parser = ProbabilisticCKYParser(grammar)

    # Test using a sentence from the training dataset
    sentence = " ".join(cnf_trees[0].leaves())

    print("\nTest sentence: - cky_parser.py:218")
    print(sentence)

    predicted_tree, probability = parser.parse(sentence)

    if predicted_tree is not None:

        print("\nCKY parsing successful! - cky_parser.py:225")

        print("\nParse probability: - cky_parser.py:227")
        print(probability)

        print("\nPredicted parse tree: - cky_parser.py:230")
        print(predicted_tree)

    else:

        print("\nNo parse found for the sentence. - cky_parser.py:235")
