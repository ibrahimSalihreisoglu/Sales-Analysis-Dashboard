# Sales Analysis Dashboard

Power BI sales analysis dashboard covering 2022–2023 sales across Turkey. The repository contains the source Excel workbooks, a dashboard screenshot and a published interactive report.

## Dashboard Preview

![Dashboard](Dashboard.png)

## Published dashboard

[Open the interactive Power BI report](https://app.powerbi.com/view?r=eyJrIjoiN2FjODIyMmUtMmRiYi00NjkwLTljYmQtOWVhNWE5Y2VlZmMwIiwidCI6IjQwM2RmZTQxLWU5NmMtNDkwYy05NTZmLWY0NzZjMGI5MDA1OSIsImMiOjl9)

> The editable `.pbix` project file is not currently included. See [POWERBI_REBUILD_GUIDE.md](POWERBI_REBUILD_GUIDE.md) for the documented rebuild process, model design, DAX templates and validation checklist.

## Features

- Product-level sales ranking (White Goods, Electronics, Computer Parts)
- Monthly sales trend analysis
- Regional sales distribution on an interactive Turkey map
- Category breakdown with proportional comparison
- Dynamic year and month filtering

## Key Insights

- Electronics leads with approximately 42% of total sales
- Black Sea region tops regional sales at ₺765M
- Monthly sales fluctuate between ₺265M–292M

These are figures shown in the existing report description; recalculate and reconcile them from the source workbooks when refreshing the report.

## Source files

- `2022_datasi.xlsx` and `2023_datasi.xlsx`: annual sales workbooks
- `musteriler.xlsx`: customer reference data
- `kategoriler.xlsx`: product category reference data
- `bolge_tablosu.xlsx`: regional mapping/reference data

Run the workbook integrity and schema check locally:

```bash
python -m pip install pandas openpyxl
python validate_workbooks.py
```

The script writes `workbook_validation.json` with sheet names, column names, row counts, missing cells and duplicate-row counts. These checks validate workbook structure, not business totals or the Power BI model.

## Tools

- Power BI
- DAX
- Microsoft Azure Maps
- Python (workbook validation)

## Author

**İbrahim Salihreisoğlu**
- [LinkedIn](https://www.linkedin.com/in/ibrahim-salihreisoglu-ab931a260/)
