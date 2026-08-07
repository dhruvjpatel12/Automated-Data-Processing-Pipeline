# Automated Data Processing Pipeline

A modular Python pipeline that ingests, cleans, transforms, and exports structured datasets.
Demonstrates OOP design patterns, modular architecture, and clean, maintainable code.

## 📁 Structure

```
data-pipeline/
├── pipeline.py          # Main pipeline orchestrator
├── data_loader.py       # Module 1: Load raw CSV data
├── data_cleaner.py      # Module 2: Clean and validate data
├── data_transformer.py  # Module 3: Transform and enrich data
├── data_exporter.py     # Module 4: Export results to CSV/summary
├── sample_data.csv      # Sample raw input data
└── README.md
```

## ▶️ How to Run

```bash
pip install pandas numpy
python pipeline.py
```

## 🧠 Design Principles Applied

- **OOP** — each stage is a class with clear responsibilities
- **Modularity** — each file is independently testable
- **Clean code** — descriptive names, docstrings, comments
- **Separation of concerns** — load / clean / transform / export are separate layers

## Pipeline Stages

```
[Raw CSV] → DataLoader → DataCleaner → DataTransformer → DataExporter → [Cleaned CSV + Summary]
```

## 👨‍💻 Author
Dhruv Patel — Data Science & Analytics Intern, Amdox Technologies
