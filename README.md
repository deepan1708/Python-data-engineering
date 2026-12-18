# Python for Data Engineering

## About

I am transitioning into data engineering from a non-IT background. This repository is my public record of that journey: each topic is learned from the fundamentals, practised with code I write myself, and tested against the kind of questions asked in data engineering interviews.

**What you will find here**

- Clean, commented Python solutions grouped by topic
- Data-engineering-flavoured examples (rows as dictionaries, CSV cleaning, validation) instead of toy problems
- Interview-style questions for each topic
- A steady commit history showing progress over time

---

## Learning Roadmap

| # | Module | Topics | Status |
|---|--------|--------|--------|
| 01 | Basics | Variables, data types, type conversion, f-strings | ✅ Done |
| 02 | Data structures | Lists, dictionaries, list of dicts as a table | ✅ Done |
| 03 | Functions | Parameters, return values, docstrings | ✅ Done |
| 04 | Control flow | if-else, for and while loops, pattern problems | 🔄 In progress |
| 05 | File handling | Reading and writing text files, paths | ⬜ Planned |
| 06 | CSV and JSON | `csv` and `json` modules, parsing, writing | ⬜ Planned |
| 07 | Error handling and logging | try/except, custom errors, `logging` | ⬜ Planned |
| 08 | pandas | DataFrames, cleaning, grouping, merging | ⬜ Planned |
| 09 | Databases with Python | PostgreSQL via `psycopg2` / SQLAlchemy | ⬜ Planned |
| 10 | Mini ETL project | Extract, transform, load with logging | ⬜ Planned |

Legend: ✅ completed · 🔄 in progress · ⬜ planned

---

## Repository Structure

```
Python-data-engineering/
├── README.md
├── requirements.txt
├── .gitignore
├── 01_basics/
│   ├── 01_variables_datatypes.py
│   ├── 02_lists_dicts.py
│   └── 03_functions.py
├── data/
│   └── sample.csv
└── ...                     # new modules are added as each topic is completed
```

Folders are numbered in the order they are learned. Raw and sample data lives in `data/`.

---

## Getting Started

### Prerequisites

- Python 3.10 or newer
- Git

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/deepan1708/Python-data-engineering.git
cd Python-data-engineering

# 2. Create and activate a virtual environment (Git Bash on Windows)
python -m venv venv
source venv/Scripts/activate

# macOS / Linux:
# source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Run an exercise

```bash
python 01_basics/01_variables_datatypes.py
```

### Run notebooks (where used)

```bash
jupyter notebook
```

---

## How Each Topic Is Organised

Every module follows the same routine:

1. **Theory first.** Short notes on the concept, written in my own words.
2. **Hand-written practice.** Exercises solved without copy-paste, including predicting output before running.
3. **Data-engineering examples.** The concept applied to rows, files, or records.
4. **Interview questions.** Common questions and answers for the topic.

---

## Planned Projects

- **CSV cleaning pipeline:** clean and validate a messy public dataset, with before/after row counts.
- **CSV to PostgreSQL loader:** create tables and load files using Python.
- **API to PostgreSQL ETL:** extract from a public API, transform with pandas, load into PostgreSQL, with logging and error handling.

Each project will have its own README covering the problem, architecture, how to run it, and sample output.

---

## Related Repositories

- [SQL-for-Data-engineering](https://github.com/deepan1708/SQL-for-Data-engineering): SQL concepts, practice queries, and real-world problems for data engineering and interview preparation.

---

## Author

**Deepan Saravanan**
Aspiring Data Engineer | SQL | Python | ETL
Tamil Nadu, India

- GitHub: [@deepan1708](https://github.com/deepan1708)
- LinkedIn: www.linkedin.com/in/deepan-dataengineer

Feedback and suggestions are welcome. Feel free to open an issue.
