# Data Validation Testing for Financial Reports

## Author
**Davis Niranjan**

---

## Project Overview

Financial systems rely on accurate and consistent data across multiple layers such as databases, APIs, and user interfaces. Even a small mismatch can lead to reconciliation failures, incorrect reports, or compliance issues.

This project implements an **end-to-end data validation testing framework** to verify the consistency and integrity of financial transaction data across:
- Database layer (SQL)
- API layer
- UI layer (simulated)

Automated tests are written using **Pytest**, and validation results are delivered as an **HTML test report**.

---

## Use Case

- Prevents reconciliation and reporting errors  
- Detects mismatches between DB, API, and UI data  
- Ensures financial transaction accuracy before reporting  

This type of validation is commonly used in:
- Banking systems
- FinTech platforms
- Financial reporting pipelines
- Data quality assurance teams

---

## Tech Stack

- **Python 3.10**
- **SQL (SQLite)**
- **Pandas**
- **Pytest**
- **Flask** (mock API)
- **pytest-html** (report generation)

---
##  Sample Data Description

### Financial Transactions (CSV)
Each transaction contains:
- `transaction_id`
- `account_id`
- `amount`
- `transaction_type` (CREDIT / DEBIT)
- `transaction_date`

This data is loaded into the database and used across all validation layers.

---

##  Initialization & Setup

###  Clone the Repository
```bash
git clone <your-repo-url>
cd financial-data-validation
```

### Create Virtual Environment 
python -m venv venv
venv\Scripts\activate  

### Install Dependencies
pip install -r requirements.txt

### Initialize the Database

This step loads the CSV transaction data into a SQLite database.

cd database
python init_db.py
cd ..

### Start the API Server

The API simulates a backend service exposing transaction data.

cd api
python app.py

API runs at:
http://127.0.0.1:5000/transactions

### Run Tests with HTML Report

From the project root directory:
pytest tests/ --html=reports/validation_report.html

---
