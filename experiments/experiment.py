
import os
import sys
import random
import time

# Add src folder to Python path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_PATH = os.path.join(PROJECT_ROOT, "src")
sys.path.insert(0, SRC_PATH)

from data_loader import load_treebank
from cnf import convert_trees_to_cnf
from grammar_induction import induce_grammar
from cky_parser import ProbabilisticCKYParser
from evaluation import evaluate_parse


def split_dataset(trees, train_ratio=0.8, seed=42):
    """Split the dataset into training and testing sets."""

    shuffled = list(trees)
    random.Random(seed).shuffle(shuffled)

    split_index = int(len(shuffled) * train_ratio)

    return shuffled[:split_index], shuffled[split_index:]


def run_experiment():

    start_time = time.perf_counter()

    print("\n - experiment.py:34" + "=" * 60)
    print("PCFG AND PROBABILISTIC CKY PARSING EXPERIMENT - experiment.py:35")
    print("= - experiment.py:36" * 60)

    # 1. Load Penn Treebank
    print("\n1. Loading Penn Treebank... - experiment.py:39")

    trees = load_treebank()

    print("Total sentences: - experiment.py:43", len(trees))

    # 2. Split original trees
    print("\n2. Splitting dataset... - experiment.py:46")

    train_trees, test_trees = split_dataset(trees)

    print("Training sentences: - experiment.py:50", len(train_trees))
    print("Testing sentences: - experiment.py:51", len(test_trees))

    # 3. Convert training and testing trees to CNF
    print("\n3. Converting training trees to CNF... - experiment.py:54")

    train_cnf = convert_trees_to_cnf(train_trees)

    print("Training CNF conversion completed. - experiment.py:58")

    print("\nConverting testing trees to CNF... - experiment.py:60")

    test_cnf = convert_trees_to_cnf(test_trees)

    print("Testing CNF conversion completed. - experiment.py:64")

    # 4. Induce PCFG from training data
    print("\n4. Inducing PCFG grammar... - experiment.py:67")

    grammar, production_counts, probabilities = induce_grammar(
        train_cnf
    )

    print("PCFG induction completed. - experiment.py:73")
    print("Unique grammar productions: - experiment.py:74", len(grammar.productions()))
    print("Start symbol: - experiment.py:75", grammar.start())

    # 5. Initialize CKY parser
    print("\n5. Initializing probabilistic CKY parser... - experiment.py:78")

    parser = ProbabilisticCKYParser(grammar)

    print("CKY parser initialized. - experiment.py:82")

    # 6. Evaluate test sentences
    print("\n6. Evaluating test sentences... - experiment.py:85")
    print("" * 60)

    total_sentences = len(test_trees)
    parsed_sentences = 0

    precision_total = 0.0
    recall_total = 0.0
    f1_total = 0.0
    crossing_total = 0

    for index, (original_tree, gold_tree) in enumerate(
        zip(test_trees, test_cnf), start=1
    ):

        sentence = " ".join(original_tree.leaves())

        predicted_tree, probability = parser.parse(sentence)

        if predicted_tree is not None:

            parsed_sentences += 1

            scores = evaluate_parse(
                gold_tree,
                predicted_tree
            )

            precision_total += scores["precision"]
            recall_total += scores["recall"]
            f1_total += scores["f1"]
            crossing_total += scores["crossing_brackets"]

        if index % 100 == 0 or index == total_sentences:
            print(
                f"Processed {index}/{total_sentences} sentences | "
                f"Successfully parsed: {parsed_sentences}"
            )

    # 7. Calculate results
    coverage = (
        parsed_sentences / total_sentences
        if total_sentences else 0.0
    )

    if parsed_sentences > 0:

        average_precision = precision_total / parsed_sentences
        average_recall = recall_total / parsed_sentences
        average_f1 = f1_total / parsed_sentences
        average_crossing = crossing_total / parsed_sentences

    else:

        average_precision = 0.0
        average_recall = 0.0
        average_f1 = 0.0
        average_crossing = 0.0

    # Also calculate averages over every test sentence,
    # counting sentences that could not be parsed as zero scores.
    all_sentence_precision = precision_total / total_sentences if total_sentences else 0.0
    all_sentence_recall = recall_total / total_sentences if total_sentences else 0.0
    all_sentence_f1 = f1_total / total_sentences if total_sentences else 0.0

    elapsed_time = time.perf_counter() - start_time

    # 8. Display results
    print("\n - experiment.py:153" + "=" * 60)
    print("FINAL EXPERIMENT RESULTS - experiment.py:154")
    print("= - experiment.py:155" * 60)

    print("\nDATASET SUMMARY - experiment.py:157")
    print("Total sentences: - experiment.py:158", len(trees))
    print("Training sentences: - experiment.py:159", len(train_trees))
    print("Testing sentences: - experiment.py:160", total_sentences)
    print("Unique grammar productions: - experiment.py:161", len(grammar.productions()))

    print("\nPARSING PERFORMANCE - experiment.py:163")
    print("Successfully parsed: - experiment.py:164", parsed_sentences)
    print("Unparsed sentences: - experiment.py:165", total_sentences - parsed_sentences)
    print(f"Parsing coverage: {coverage:.4f} ({coverage * 100:.2f}%) - experiment.py:166")

    print("\nAVERAGE METRICS ON SUCCESSFULLY PARSED SENTENCES - experiment.py:168")
    print(f"Precision: {average_precision:.4f} - experiment.py:169")
    print(f"Recall: {average_recall:.4f} - experiment.py:170")
    print(f"F1Score: {average_f1:.4f} - experiment.py:171")
    print(f"Average crossing brackets: {average_crossing:.4f} - experiment.py:172")

    print("\nAVERAGE METRICS ON ALL TEST SENTENCES - experiment.py:174")
    print(f"Precision: {all_sentence_precision:.4f} - experiment.py:175")
    print(f"Recall: {all_sentence_recall:.4f} - experiment.py:176")
    print(f"F1Score: {all_sentence_f1:.4f} - experiment.py:177")

    print(f"\nTotal execution time: {elapsed_time:.2f} seconds - experiment.py:179")

    print("\nExperiment completed. - experiment.py:181")
    print("= - experiment.py:182" * 60)


if __name__ == "__main__":
    run_experiment()
