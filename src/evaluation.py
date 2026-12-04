
def get_constituents(tree):
    """
    Extract labeled constituent spans from a parse tree.
    Excludes the root, preterminals and artificial CNF nodes.
    """

    constituents = set()

    def traverse(node, start, is_root=False):

        if not hasattr(node, "label"):
            return start + 1

        current = start
        leaf_count = len(node.leaves())

        for child in node:

            current = traverse(
                child,
                current
            )

        label = node.label()

        if (
            not is_root
            and leaf_count > 1
            and "|<" not in label
        ):

            constituents.add(
                (start, current, label)
            )

        return current

    traverse(tree, 0, is_root=True)

    return constituents


def calculate_precision_recall_f1(gold_tree, predicted_tree):

    gold = get_constituents(gold_tree)
    predicted = get_constituents(predicted_tree)

    if not predicted and not gold:
        return 1.0, 1.0, 1.0

    if not predicted or not gold:
        return 0.0, 0.0, 0.0

    correct = len(gold.intersection(predicted))

    precision = correct / len(predicted)
    recall = correct / len(gold)

    if precision + recall == 0:
        f1 = 0.0
    else:
        f1 = (
            2 * precision * recall
            / (precision + recall)
        )

    return precision, recall, f1


def count_crossing_brackets(gold_tree, predicted_tree):

    gold = get_constituents(gold_tree)
    predicted = get_constituents(predicted_tree)

    crossing_count = 0

    for p_start, p_end, _ in predicted:

        for g_start, g_end, _ in gold:

            crossing = (
                p_start < g_start < p_end < g_end
                or
                g_start < p_start < g_end < p_end
            )

            if crossing:
                crossing_count += 1

    return crossing_count


def evaluate_parse(gold_tree, predicted_tree):

    if predicted_tree is None:

        return {
            "precision": 0.0,
            "recall": 0.0,
            "f1": 0.0,
            "crossing_brackets": 0
        }

    precision, recall, f1 = (
        calculate_precision_recall_f1(
            gold_tree,
            predicted_tree
        )
    )

    crossing = count_crossing_brackets(
        gold_tree,
        predicted_tree
    )

    return {
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "crossing_brackets": crossing
    }


if __name__ == "__main__":

    from nltk.tree import Tree

    gold = Tree.fromstring(
        "(S (NP (DT The) (NN cat)) "
        "(VP (VBD sat) (PP (IN on) "
        "(NP (DT the) (NN mat)))))"
    )

    predicted = Tree.fromstring(
        "(S (NP (DT The) (NN cat)) "
        "(VP (VBD sat) (PP (IN on) "
        "(NP (DT the) (NN mat)))))"
    )

    scores = evaluate_parse(gold, predicted)

    print("EVALUATION TEST - evaluation.py:143")
    print("= - evaluation.py:144" * 40)
    print("Precision: - evaluation.py:145", scores["precision"])
    print("Recall: - evaluation.py:146", scores["recall"])
    print("F1Score: - evaluation.py:147", scores["f1"])
    print("Crossing Brackets: - evaluation.py:148", scores["crossing_brackets"])
