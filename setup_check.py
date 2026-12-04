
import sys
import nltk
from nltk.corpus import treebank

def main():
    print("= - setup_check.py:7" * 55)
    print("PCFG AND CKY PARSING  SETUP CHECK - setup_check.py:8")
    print("= - setup_check.py:9" * 55)

    print("\nPython version: - setup_check.py:11", sys.version.split()[0])
    print("NLTK version: - setup_check.py:12", nltk.__version__)

    print("\nChecking Penn Treebank corpus... - setup_check.py:14")

    try:
        nltk.data.find("corpora/treebank")
    except LookupError:
        print("Downloading Penn Treebank corpus... - setup_check.py:19")
        nltk.download("treebank")

    try:
        file_ids = treebank.fileids()
        sentences = treebank.parsed_sents()

        print("\nCorpus loaded successfully! - setup_check.py:26")
        print("Number of corpus files: - setup_check.py:27", len(file_ids))
        print("Number of parsed sentences: - setup_check.py:28", len(sentences))

        if sentences:
            print("\nSample sentence: - setup_check.py:31")
            print(" ".join(sentences[0].leaves()))

            print("\nSample parse tree: - setup_check.py:34")
            print(sentences[0])

        print("\nSetup check completed successfully! - setup_check.py:37")

    except LookupError as error:
        print("Corpus loading failed: - setup_check.py:40", error)

if __name__ == "__main__":
    main()
