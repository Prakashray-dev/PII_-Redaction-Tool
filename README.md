# PII Redaction Tool

## Project Overview

The PII Redaction Tool is a Python-based application that automatically detects and replaces Personally Identifiable Information (PII) from Microsoft Word (.docx) documents.

The project combines Regular Expressions (Regex), Named Entity Recognition (NER) using spaCy, and the Faker library to detect sensitive information and replace it with realistic fake data while preserving the original document structure.



## Features

- Detect Email Addresses
- Detect Phone Numbers
- Detect IP Addresses
- Detect Dates of Birth (DOB)
- Detect Credit Card Numbers
- Detect Social Security Numbers (SSN)
- Detect Person Names using spaCy NER
- Detect Company Names using spaCy NER
- Detect Locations using spaCy NER
- Replace detected PII with realistic fake values
- Generate a redacted Microsoft Word document



## Technologies Used

- Python 3
- python-docx
- spaCy
- Faker
- Regular Expressions (Regex)


## Project Structure


PII-Redaction-Tool/
│
├── input/
│   └── Red Herring Prospectus.docx
│
├── output/
│   └── Redacted_Prospectus.docx
│
├── src/
│   ├── main.py
│   ├── detector.py
│   ├── ner_detector.py
│   ├── replacer.py
│   └── redactor.py
│
├── requirements.txt
└── README.md



## Installation

Clone the repository

```bash
git clone https://github.com/Prakashray-dev/PII_-Redaction-Tool.git
```

Move into the project

```bash
cd PII-Redaction-Tool
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Download spaCy model

```bash
python -m spacy download en_core_web_sm
```

---

## Running the Project

```bash
python src/main.py
```

The redacted document will be generated inside the **output/** folder.

---

## Approach

### 1. Regex Detection

Regex is used to detect structured PII such as

- Emails
- Phone Numbers
- IP Addresses
- Credit Cards
- SSN
- Dates of Birth

### 2. Named Entity Recognition (NER)

The spaCy English language model (`en_core_web_sm`) is used to detect

- Person Names
- Organizations
- Locations

### 3. Fake Data Generation

The Faker library generates realistic replacement values for detected PII.

### 4. Document Redaction

Detected entities are replaced with fake values while preserving most document formatting.

---

## Limitations

- spaCy may incorrectly classify some legal terms as organizations, resulting in false positives.
- Some PII spanning multiple Word runs may not be replaced.
- The current implementation is designed for `.docx` documents only.

---

## Future Improvements

- Improve NER precision using custom-trained models.
- Support PDF documents.
- Build a Streamlit web interface.
- Add logging and configuration files.
- Improve replacement accuracy for complex document formatting.

---

## Author

**Prakash Kumar**

B.Tech, Electronics and Communication Engineering

National Institute of Technology Agartala