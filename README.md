
# 📊 Business Expense Automation & Dashboard

## **Description**

A Python project that automates cleaning and storing business expense data, and provides an interactive **Streamlit dashboard** to visualize expenses by department and category.

---

## **Features**

* Validate and clean expense data from CSV files.
* Store cleaned data in a **SQLite database**.
* Interactive dashboard with **tables and bar charts**.
* Analyze spending trends by department and category.

---

## **Folder Structure**

```
Business Process Automation + Dashboard/
│
├─ scripts/
│   ├─ validate_data.py       # Clean and validate CSV
│   ├─ load_data.py           # Load cleaned CSV into SQLite
│   ├─ app.py                 # Streamlit dashboard
│   ├─ expenses.csv           # Original CSV file
│   └─ expenses_cleaned.csv   # Cleaned CSV (generated)
│
├─ README.md                  # Project documentation
└─ requirements.txt           # Dependencies
```

---

## **Installation**

1. Clone the repository:

```bash
git clone <your-repo-url>
cd "Business Process Automation + Dashboard"
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

**requirements.txt**:

```
pandas
streamlit
```

---

## **Usage**

1. **Clean the CSV file**:

```bash
python scripts/validate_data.py
```

2. **Load data into SQLite database**:

```bash
python scripts/load_data.py
```

3. **Run the Streamlit dashboard**:

```bash
python -m streamlit run scripts/app.py
```

Open the provided URL (usually `http://localhost:8501`) in your browser.

---

## **Notes**

* Ensure `expenses.csv` is present before running `validate_data.py`.
* `expenses_cleaned.csv` and `expenses.db` are generated automatically.
* The dashboard requires `expenses.db` to run.

---

## **Future Enhancements**

* Add date-based filtering and time series charts.
* Export reports to CSV, Excel, or PDF.
* Interactive drill-down charts with Plotly or Altair.
* User authentication for secure dashboards.

---
