# NLP-TEXT-CLEANING-AND-PII-MASKING

Python NLP project for **text cleaning, rule-based sentiment analysis, and PII masking/redaction** from text files and datasets.

---

## Overview

This repository contains two practical NLP pipelines:

### 1) Sentiment Analysis + Text Cleaning Pipeline

A rule-based NLP workflow that:

* reads text data from **CSV, TXT, XLSX, or XLS**
* automatically detects a likely text column
* cleans noisy text by removing:

  * URLs
  * HTML tags
  * mentions
  * special characters
  * stopwords
* classifies each text as:

  * **Positive**
  * **Negative**
  * **Neutral**
* saves the cleaned output into a CSV file

### 2) PII Masking Pipeline

A text redaction pipeline that detects and masks sensitive personal information from text messages, such as:

* phone numbers
* email addresses
* Aadhaar numbers
* PAN numbers
* bank account numbers
* card numbers
* IFSC codes
* postal PIN codes
* URLs
* basic address patterns

The output is a masked text file where detected sensitive data is replaced with tags like:

* `[PHONE_REDACTED]`
* `[EMAIL_REDACTED]`
* `[AADHAAR_REDACTED]`

---

## Project Structure

```bash
NLP-TEXT-CLEANING-AND-PII-MASKING/
│
├── main.py                  # Sentiment analysis + text cleaning pipeline
├── mask_clean.py            # PII masking / redaction pipeline
├── input.txt                # Sample input file for masking pipeline
├── README.md
├── requirements.txt
├── pyproject.toml
├── .gitignore
│
└── CLEANED MESSAGE/
    └── masked_messages.txt  # Example masked output
```

> If you later add sample CSV files or sentiment outputs, you can create folders like:
>
> * `sample_data/`
> * `output_examples/`

---

## Features

### Sentiment Analysis Pipeline

* Supports **CSV / TXT / XLSX / XLS**
* Auto-detects text-like columns such as:

  * `text`
  * `review`
  * `comment`
  * `feedback`
  * `content`
  * `message`
* Cleans and normalizes text
* Uses a simple **positive vs negative keyword dictionary**
* Exports cleaned text + sentiment labels to CSV

### PII Masking Pipeline

* Detects multiple sensitive data types using **regex**
* Masks PII in raw text messages
* Saves cleaned output into a `.txt` file
* Useful for:

  * privacy-safe NLP preprocessing
  * redaction before model training
  * secure text logging
  * demo datasets for projects

---

## Supported PII Types

The masking pipeline currently supports:

* **PHONE**
* **EMAIL**
* **ACCOUNT**
* **CARD**
* **AADHAAR**
* **PAN**
* **IFSC**
* **PIN_CODE**
* **URL**
* **ADDRESS**

Example output tags:

* `[PHONE_REDACTED]`
* `[EMAIL_REDACTED]`
* `[ACCOUNT_REDACTED]`
* `[CARD_REDACTED]`
* `[AADHAAR_REDACTED]`
* `[PAN_REDACTED]`

---

## Installation

Install Python **3.10+** (recommended), then run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

---

## Run the Sentiment Analysis Pipeline

Open `main.py` and update these two paths:

```python
INPUT_PATH = r"E:\AI AGENTS\NLP\1\IMDB Dataset - IMDB Dataset.csv"
OUTPUT_FOLDER = r"E:\AI AGENTS\NLP\1\CLEANED DATA\output"
```

Then run:

```powershell
python main.py
```

### Output

The script generates a CSV like:

```bash
cleaned_sentiment_output.csv
```

with columns such as:

* `original_text`
* `cleaned_text`
* `sentiment`

---

## Run the PII Masking Pipeline

Open `mask_clean.py` and update these two paths:

```python
INPUT_PATH = r"E:\AI AGENTS\NLP\1\input.txt"
OUTPUT_FOLDER = r"E:\AI AGENTS\NLP\1\CLEANED MESSAGE"
```

Then run:

```powershell
python mask_clean.py
```

### Output

The script generates:

```bash
masked_messages.txt
```

where detected personal information is automatically redacted.

---

## Example Use Cases

This project can be used for:

* **review sentiment analysis**
* **text preprocessing before NLP modeling**
* **privacy-safe data cleaning**
* **masking sensitive information in chat logs**
* **preparing safe datasets for machine learning**
* **building beginner NLP portfolio projects**

---

## Example Sentiment Flow

**Input review**

```text
I absolutely love this product! Fast delivery and excellent quality.
```

**Cleaned text**

```text
absolutely love product fast delivery excellent quality
```

**Predicted sentiment**

```text
Positive
```

---

## Example PII Masking Flow

**Input message**

```text
My phone number is 9876543210 and my email is demo@gmail.com
```

**Masked output**

```text
My phone number is [PHONE_REDACTED] and my email is [EMAIL_REDACTED]
```

---

## Tech Stack

* **Python**
* **Pandas**
* **Regex (re)**
* **OS / file handling**
* **Rule-based NLP preprocessing**

---

## Limitations

This project currently uses a **rule-based approach**, so it has some limitations:

* sentiment classification is keyword-based, not ML-based
* sarcasm / context-heavy sentiment may not be detected correctly
* regex-based PII masking may miss unusual formats
* address detection is basic and pattern-driven

---

## Future Improvements

Possible upgrades for this project:

* add **NLTK / spaCy preprocessing**
* add **TF-IDF + Logistic Regression sentiment model**
* add **Named Entity Recognition (NER)** for stronger PII detection
* support **JSON and PDF input**
* build a **Streamlit UI**
* export masking reports with counts by PII type
* add unit tests and benchmark datasets

---

## Author

**Akash Nagar**

If you want, you can extend this repository into a complete NLP portfolio by adding:

* spam detection
* fake review detection
* resume parser
* keyword extraction
* text classification projects
