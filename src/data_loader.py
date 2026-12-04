
"""
Data Loader Module
Loads Penn Treebank parsed sentences and creates
reproducible training, development and testing splits.
"""

import random
import nltk
from nltk.corpus import treebank


def load_treebank():
    """Load parsed sentences from the NLTK Penn Treebank."""

    try:
        nltk.data.find("corpora/treebank")
    except LookupError:
        nltk.download("treebank", quiet=True)

    sentences = treebank.parsed_sents()

    if not sentences:
        raise ValueError("Penn Treebank contains no parsed sentences.")

    return sentences


def split_dataset(sentences, train_ratio=0.8,
                  dev_ratio=0.1, test_ratio=0.1, seed=42):
    """Split sentences into reproducible train, dev and test sets."""

    if not sentences:
        raise ValueError("The sentence dataset is empty.")

    if not abs(train_ratio + dev_ratio + test_ratio - 1.0) < 1e-9:
        raise ValueError("Split ratios must add up to 1.")

    indices = list(range(len(sentences)))
    random.Random(seed).shuffle(indices)

    train_end = int(len(indices) * train_ratio)
    dev_end = train_end + int(len(indices) * dev_ratio)

    train_data = [sentences[i] for i in indices[:train_end]]
    dev_data = [sentences[i] for i in indices[train_end:dev_end]]
    test_data = [sentences[i] for i in indices[dev_end:]]

    return train_data, dev_data, test_data


if __name__ == "__main__":

    data = load_treebank()

    train, dev, test = split_dataset(data)

    print("= - data_loader.py:58" * 45)
    print("PENN TREEBANK DATASET SPLIT - data_loader.py:59")
    print("= - data_loader.py:60" * 45)

    print("Total sentences: - data_loader.py:62", len(data))
    print("Training sentences: - data_loader.py:63", len(train))
    print("Development sentences: - data_loader.py:64", len(dev))
    print("Testing sentences: - data_loader.py:65", len(test))

    print("\nSample training sentence: - data_loader.py:67")
    print(" ".join(train[0].leaves()))

    print("\nRandom seed: 42 - data_loader.py:70")
    print("Data loading completed successfully! - data_loader.py:71")
