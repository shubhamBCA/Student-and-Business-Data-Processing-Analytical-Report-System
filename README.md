# Student Data Processing & Reporting System

Console Based |Menu Driven Program |Python 3.8+ | NumPy | Pandas

## Setup
    pip install numpy pandas datetime

## Run
    python main.py      # full pipeline, prints reports, saves to output/

## Files
| File               | Purpose |
|--------------------|---|
| DataLoading.py     | Load CSV / overview / column validation |
| DataCleaning.py    | Duplicates, missing values, invalid values, text standardisation |
| Collections_Ops.py | list / tuple / set / dict processing |
| Numpy_Analysis.py  | Statistics, masking, clip, where |
| FilteringModule.py | filter, sort, groupby, frequency, crosstab |
| Pandas_Analysis.py | Derived columns,About Dataset ,Drop column, merge |
| Reports.py         | Student, Sales, Data Quality reports |
| Generate_Data.py   | Data export in csv format |
| main.py            | Orchestrates the pipeline |

## Assumptions
Marks are out of 100, pass mark 35 per subject, attendance threshold 75%. Original CSVs are never modified.
columns are case sensitivity and it in lowercase