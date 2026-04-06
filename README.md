# Plagiarism Check

This project detects plagiarism using a dataset and a machine learning model.

## Files

- `app.py` — main application entry point
- `data_prep.py` — data preprocessing utilities
- `model.py` — model training and prediction logic
- `utils.py` — helper functions
- `plagiarism_dataset.csv` — dataset used for training/evaluation
- `requirements.txt` — Python dependencies
- `sample_data/original.txt` — sample original text
- `sample_data/submission.txt` — sample submission text

## Setup

```powershell
python -m pip install -r requirements.txt
```

## Usage

```powershell
python app.py
```

## Notes

- I recommend not committing large model artifacts or binary files.
- The `.gitignore` file already excludes Python cache files and common local artifacts.
