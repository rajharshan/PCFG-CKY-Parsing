# PCFG and Probabilistic CKY Parsing

### Implementation of Probabilistic Context-Free Grammar Induction and Probabilistic CKY Parsing Using the Penn Treebank

## 1. Project Overview

This project implements a **Probabilistic Context-Free Grammar (PCFG)** induction system and a **Probabilistic Cocke–Kasami–Younger (CKY) parser** using Python and the Penn Treebank corpus.

The project focuses on learning probabilistic grammar rules from syntactically annotated sentences and applying dynamic programming to identify the most probable parse tree for an input sentence.

The implementation includes grammar induction, Chomsky Normal Form (CNF) conversion, probabilistic CKY parsing, parse-tree reconstruction, and evaluation of parsing performance.

## 2. Abstract

Natural Language Processing (NLP) involves enabling computers to understand and process human language. Syntactic parsing is an important NLP task that identifies the grammatical structure of a sentence.

This project presents an implementation of Probabilistic Context-Free Grammar (PCFG) induction and probabilistic CKY parsing. The Penn Treebank corpus is used as the source of syntactically annotated sentences. The grammar is induced by extracting production rules from parse trees and estimating their probabilities using Maximum Likelihood Estimation (MLE).

The induced grammar is transformed into Chomsky Normal Form (CNF) to support CKY parsing. A probabilistic CKY parser is implemented using dynamic programming, log probabilities, and backpointers to identify and reconstruct the most probable parse tree.

The system is evaluated using parsing coverage, precision, recall, F1-score, and crossing-bracket measurements. The experimental results demonstrate the working of PCFG induction and probabilistic parsing while also highlighting limitations caused by grammar sparsity and unseen lexical items.

## 3. Problem Statement

To develop a probabilistic syntactic parsing system that learns grammar production rules and their probabilities from a treebank corpus and uses the induced grammar to generate the most probable syntactic parse tree for a given sentence.

## 4. Objectives

- To understand Context-Free Grammar and Probabilistic Context-Free Grammar.
- To load and process syntactically annotated sentences from the Penn Treebank.
- To convert parse trees into Chomsky Normal Form.
- To induce a PCFG using Maximum Likelihood Estimation.
- To implement probabilistic CKY parsing using dynamic programming.
- To reconstruct parse trees using backpointers.
- To evaluate parsing performance using standard constituent-based measurements.
- To analyze the limitations of probabilistic parsing.

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Core implementation |
| NLTK | Treebank access and grammar utilities |
| Penn Treebank | Syntactic training and testing data |
| PCFG | Probabilistic grammar representation |
| CKY Algorithm | Dynamic programming-based parsing |
| Git and GitHub | Version control and project hosting |

## 6. Dataset

The project uses the **Penn Treebank corpus**, accessed through the NLTK library.

The corpus contains syntactically annotated sentences represented as parse trees. These trees are used to extract grammatical production rules and estimate their probabilities.

Dataset information:

- Dataset: Penn Treebank
- Library: NLTK
- Total parsed sentences: 3,914
- Corpus files: 199
- Data representation: Syntactic parse trees

The dataset is divided into training and testing sets using an 80:20 split with a fixed random seed of 42.

- Training sentences: 3,131
- Testing sentences: 783

## 7. Methodology

The project follows these major stages:

### 7.1 Data Loading

The Penn Treebank corpus is loaded using the NLTK library. Parsed sentences are retrieved as tree structures containing grammatical categories and their relationships.

### 7.2 Chomsky Normal Form Conversion

The parse trees are converted into Chomsky Normal Form (CNF).

CNF conversion ensures that grammar productions follow the structure required by the CKY parsing algorithm:

- Binary production: A → B C
- Lexical production: A → word

Unary productions are collapsed as part of preprocessing, and longer productions are binarized.

### 7.3 PCFG Induction

A Probabilistic Context-Free Grammar is induced from the training parse trees.

The probability of each production rule is calculated using Maximum Likelihood Estimation:

**P(A → β) = Count(A → β) / Count(A)**

Where:

- Count(A → β) represents the number of occurrences of a production rule.
- Count(A) represents the total occurrences of all production rules having A as the left-hand side.

The resulting probabilities are used by the probabilistic parser.

### 7.4 Probabilistic CKY Parsing

The CKY algorithm is implemented using dynamic programming.

The parser maintains a chart containing the most probable derivation for different spans of the input sentence.

The implementation uses:

- Lexical grammar rules.
- Binary grammar rules.
- Log probabilities.
- Backpointers for parse reconstruction.
- Viterbi-style probability maximization.

The most probable parse tree is reconstructed using the stored backpointers.

### 7.5 Evaluation

The predicted parse trees are compared with the corresponding gold-standard parse trees.

The following evaluation measurements are calculated:

- Parsing coverage
- Precision
- Recall
- F1-score
- Crossing brackets

The evaluation code excludes the root, preterminal nodes, and artificial CNF binarization nodes from constituent comparison.

**Note:** The implementation uses its own constituent-based evaluation functions. It is not a canonical EVALB implementation.

## 8. Project Structure

```text
PCFG-CKY-Parsing/
│
├── src/
│   ├── data_loader.py
│   ├── grammar_induction.py
│   ├── cnf.py
│   ├── cky_parser.py
│   └── evaluation.py
│
├── experiments/
│   └── experiment.py
│
├── results/
│   └── experiment_results.txt
│
├── requirements.txt
├── setup_check.py
├── .gitignore
└── README.md
```

### File Descriptions

| File | Description |
|---|---|
| `data_loader.py` | Loads and displays Penn Treebank sentences. |
| `grammar_induction.py` | Extracts grammar rules and estimates PCFG probabilities. |
| `cnf.py` | Converts parse trees into Chomsky Normal Form. |
| `cky_parser.py` | Implements probabilistic CKY parsing and tree reconstruction. |
| `evaluation.py` | Calculates precision, recall, F1-score, and crossing brackets. |
| `experiment.py` | Runs the training, testing, parsing, and evaluation experiment. |
| `experiment_results.txt` | Stores the experimental results. |
| `setup_check.py` | Checks the Python and NLTK environment. |

## 9. Installation and Setup

### Prerequisites

- Python 3.11
- pip
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/rajharshan/PCFG-CKY-Parsing.git
cd PCFG-CKY-Parsing
```

### Step 2: Create a Virtual Environment

```bash
python3.11 -m venv .venv
```

### Step 3: Activate the Virtual Environment

For macOS and Linux:

```bash
source .venv/bin/activate
```

For Windows:

```bash
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Download the Penn Treebank Corpus

```bash
python -c "import nltk; nltk.download('treebank')"
```

## 10. Running the Project

Run the following commands from the project root directory.

### Check the Environment

```bash
python setup_check.py
```

### Load the Dataset

```bash
python src/data_loader.py
```

### Convert Trees into CNF

```bash
python src/cnf.py
```

### Perform PCFG Induction

```bash
python src/grammar_induction.py
```

### Run Probabilistic CKY Parsing

```bash
python src/cky_parser.py
```

### Run the Complete Experiment

```bash
python experiments/experiment.py
```

The complete experiment performs the training and testing split, induces the grammar from training data, parses the test sentences, and calculates evaluation measurements.

**Note:** The complete experiment may take several minutes to execute.

## 11. Experimental Results

The experiment was conducted using the Penn Treebank corpus with an 80:20 training and testing split.

### Dataset and Grammar Statistics

| Measurement | Result |
|---|---:|
| Total sentences | 3,914 |
| Training sentences | 3,131 |
| Testing sentences | 783 |
| Unique grammar productions | 21,925 |

### Parsing Performance

| Measurement | Result |
|---|---:|
| Successfully parsed sentences | 94 |
| Unparsed sentences | 689 |
| Parsing coverage | 12.01% |
| Total execution time | 852.64 seconds |

### Average Metrics on Successfully Parsed Sentences

| Metric | Score |
|---|---:|
| Precision | 0.4450 |
| Recall | 0.4599 |
| F1-score | 0.4505 |
| Average crossing brackets | 9.7021 |

### Average Metrics on All Test Sentences

| Metric | Score |
|---|---:|
| Precision | 0.0534 |
| Recall | 0.0552 |
| F1-score | 0.0541 |

**Result Interpretation:**

The parser successfully generated parse trees for 94 out of 783 test sentences. The F1-score on successfully parsed sentences was 0.4505, while the F1-score across all test sentences was 0.0541.

The difference between these measurements highlights the effect of low parsing coverage on overall performance.

The limited coverage may be associated with unseen lexical items and grammar-rule combinations that were not sufficiently represented in the training data.

## 12. Limitations

The current implementation has the following limitations:

- Low parsing coverage on the held-out test dataset.
- No unknown-word handling or smoothing mechanism.
- Unseen lexical items can prevent successful parsing.
- Sparse grammar production combinations can reduce parsing performance.
- Evaluation is based on custom constituent comparison rather than canonical EVALB.

## 13. Future Enhancements

The following improvements can be considered in future versions:

- Implement unknown-word handling.
- Introduce lexical smoothing techniques.
- Improve grammar coverage using additional training data.
- Explore alternative grammar induction techniques.
- Implement PP attachment ambiguity analysis.
- Compare parsing performance with established NLP parsing systems.
- Improve evaluation using standard EVALB-compatible measurements.

## 14. Conclusion

This project demonstrates the implementation of Probabilistic Context-Free Grammar induction and probabilistic CKY parsing using the Penn Treebank corpus.

The system performs treebank loading, CNF conversion, grammar induction using Maximum Likelihood Estimation, probabilistic CKY parsing, and parse-tree evaluation.

The experimental results demonstrate the working of the implemented parsing pipeline. However, the limited parsing coverage indicates that improvements in lexical handling, grammar smoothing, and rule coverage are necessary to achieve better parsing performance.

Overall, the project provides practical experience in probabilistic grammar learning, dynamic programming, syntactic parsing, and evaluation techniques in Natural Language Processing.

## 15. References

1. M. P. Marcus, B. Santorini, and M. A. Marcinkiewicz, "Building a Large Annotated Corpus of English: The Penn Treebank," *Computational Linguistics*, vol. 19, no. 2, pp. 313–330, 1993.

2. NLTK Documentation: https://www.nltk.org/

3. NLTK Penn Treebank Corpus Documentation: https://www.nltk.org/book/ch02.html

4. J. K. Cocke and T. J. Kasami, foundational work on context-free grammar parsing using dynamic programming.

---

## Author

**Harshan Raj R**

GitHub: https://github.com/rajharshan

## Repository

https://github.com/rajharshan/PCFG-CKY-Parsing

---
## Project Screenshots

### CKY Parsing Output

![CKY Parsing Output](docs/screenshots/cky_parsing_output.png)

### Experiment Results

![Experiment Results](docs/screenshots/experiment_results.png)

*This project was developed as part of academic work in Natural Language Processing.*
