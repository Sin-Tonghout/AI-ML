# CIC-MalMem-2022 Malware Classification

A Machine Learning project that detects and classifies malware using memory-forensics features from the CIC-MalMem-2022 dataset.

## Project Overview

This project uses a trained **XGBoost model** to classify memory snapshots into four categories:

- Benign
- Spyware
- Ransomware
- Trojan

### Model Performance

| Metric | Result |
|---|---:|
| Test Accuracy | 88.22% |
| Macro F1-Score | 0.8214 |
| Weighted F1-Score | 0.8819 |

## Requirements

- Windows
- Python
- Virtual environment (`.venv`)
- Required Python packages from `requirements.txt`

## Installation

1. Open the project folder in VS Code.
2. Open the terminal in the project root (`midterm`).
3. Activate your virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Install the required packages:

```powershell
pip install -r requirements.txt
```

## How to Run the Application

In the project root (`midterm`) terminal, run:

```powershell
.\.venv\Scripts\streamlit.exe run app.py
```

Streamlit will start the application and display a local URL in your terminal.

Open the URL in your browser. Usually:

```text
http://localhost:8501
```

## How to Test the Application

### 1. Single Snapshot Inspector

- Open the Single Snapshot Inspector tab.
- Select a sample from the available malware categories.
- Adjust the Volatility feature values using the sliders.
- Test missing-value handling using the NaN injection option.
- Run the prediction.
- Check the predicted malware category and confidence.

### 2. Batch CSV Inference

- Open the Batch CSV Inference tab.
- Upload a CSV file containing Volatility memory features.
- Run the prediction.
- Review the predicted malware categories and confidence scores.
- Download the prediction results as a CSV file.

## Project Structure

```text
midterm/
│
├── app.py
├── model.pkl
├── model_metadata.json
├── requirements.txt
├── .venv/
│
└── README.md
```

## Technologies Used

- Python
- Scikit-learn
- XGBoost
- Pandas
- NumPy
- Streamlit
- Pickle

## Model Information

The trained model uses 55 numerical Volatility memory-forensics features.

The preprocessing pipeline includes:

- Median imputation
- Variance threshold
- Standard scaling
- XGBoost classification

The model was tuned using `RandomizedSearchCV` with 3-fold cross-validation.

## Notes

- Run commands from the project root (`midterm`).
- Make sure `model.pkl` and `model_metadata.json` are available before starting the application.
- Use CSV files containing the expected Volatility feature columns for batch prediction.
- Do not modify or rename required model files unless you also update the application code.

## Author

ITE310 — Introduction to AI & Machine Learning

**Project:** CIC-MalMem-2022 Malware Memory Forensics Classification
