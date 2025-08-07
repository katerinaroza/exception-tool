# Exception Review Tool

This is a Streamlit-based application designed to assist in reviewing flagged records across structured datasets. It allows users to filter by key fields, review exceptions by type, assign decisions, and export the output.

## Features

- Upload a CSV file with exception flags (e.g., `Flag_Amount`, `Flag_Supplier`)
- Filter data by entity or reviewer
- View exceptions grouped by type
- Assign decisions per flagged record (Pass, Flag, Needs Review)
- Export reviewed results to Excel with a summary sheet and exception-specific tabs

## Input Format

Your CSV should include:
- `Record ID`
- `Entity`
- `Reviewer`
- One or more columns named `Flag_<ExceptionType>` (e.g., `Flag_Amount`)
- Optional: `PDF_Link` column for linking documents

Example row:
```
Record ID,Entity,Reviewer,Amount,Flag_Amount,Flag_Supplier,PDF_Link
1001,Vendor A,John,1000,False,True,https://example.com/invoice_1001.pdf
```

## How to Run

1. Install dependencies:

```bash
pip install streamlit pandas numpy openpyxl
```

2. Start the app:

```bash
streamlit run app.py
```

3. Use your browser to navigate the interface and review records.

## Files

| File | Description |
|------|-------------|
| `app.py` | Streamlit app for reviewing exceptions |
| `sample_transactions.csv` | Sample data file with exception flags |
| `requirements.txt` | Python dependencies |
| `README.md` | Project overview and instructions |

## Author

Katerina Roza  
[Email](mailto:katerinaroza@outlook.com)