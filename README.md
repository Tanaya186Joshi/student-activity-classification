# 🎓 Student Activity Classification System

A professional, user-friendly Streamlit application to classify student activities into **Co-Curricular**, **Extra-Co-Curricular**, or **Other** categories using keyword-based classification.

---

## ✅ Features
- **Multi-file support** — Upload and process multiple Excel/CSV files simultaneously
- **Smart classification** — Keyword-based engine with editable keyword lists
- **Interactive analytics** — Pie charts, bar graphs, and year-wise trends (Plotly)
- **Search & Filter** — Search across all records by any field
- **Export options** — Download filtered CSVs, full Excel, or a ZIP of all results
- **Dark academic UI** — Navy + Saffron theme, beautiful and professional

---

## 🚀 Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
streamlit run student_activity_classifier.py
```

The app will open in your browser at `http://localhost:8501`

---

## 📋 Supported File Formats
| Format | Extension |
|--------|-----------|
| Excel  | `.xlsx`, `.xls` |
| CSV    | `.csv` |

---

## 📁 Expected Columns
Your file should have a column with **"Event"**, **"Competition"**, or **"Activity"** in its name. The app auto-detects it.

Ideally include: `PRN`, `Name`, `Class`, `Academic Year`, `Name of the Event/Competition`, `Position secured`, `Date`, `Document`

---

## ⚙️ Customizing Keywords
Use the **sidebar** to add, remove, or edit classification keywords at any time — no code changes needed.

---

## 📤 Export Options
- Download **Co-Curricular**, **Extra-Co-Curricular**, or **Other** records as CSV
- Download full classified data as **Excel**
- Export all uploaded files as a single **ZIP**
