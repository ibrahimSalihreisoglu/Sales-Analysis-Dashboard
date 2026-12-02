# Sales Analysis Dashboard

Power BI sales analysis dashboard covering 2022–2023 sales across Turkey. The repository currently contains the source Excel workbooks and a dashboard screenshot; the editable Power BI (.pbix) file is not included.

## Dashboard Preview

![Dashboard](Dashboard.png)

## Published dashboard

[Open the interactive Power BI report](https://app.powerbi.com/view?r=eyJrIjoiN2FjODIyMmUtMmRiYi00NjkwLTljYmQtOWVhNWE5Y2VlZmMwIiwidCI6IjQwM2RmZTQxLWU5NmMtNDkwYy05NTZmLWY0NzZjMGI5MDA1OSIsImMiOjl9)

> The published report is available through Power BI. The editable `.pbix` project file and a full rebuild guide are not currently in this repository.

## Features

- Product-level sales ranking (White Goods, Electronics, Computer Parts)
- Monthly sales trend analysis
- Regional sales distribution on interactive Turkey map
- Category breakdown with proportional comparison
- Dynamic year & month filtering

## Key Insights

- Electronics leads with ~42% of total sales
- Black Sea region tops regional sales at ₺765M
- Monthly sales fluctuate between ₺265M–292M

## Reproducibility notes

To make this project fully reproducible, add the editable `.pbix` file, the Power Query steps, DAX measure definitions, relationships/data model screenshot, and refresh instructions. Until then, the published Power BI link and screenshot are the primary ways to inspect the dashboard.

## Tools Used

- Power BI
- DAX
- Microsoft Azure Maps

## Source files

- `2022_datasi.xlsx` and `2023_datasi.xlsx`: annual sales workbooks
- `musteriler.xlsx`: customer reference data
- `kategoriler.xlsx`: product category reference data
- `bolge_tablosu.xlsx`: regional mapping/reference data

The report describes 10,000 customers and ₺3.4B+ total sales. Recalculate these figures from the source workbooks when refreshing the report; they are not independently validated by this README.

## Author

**İbrahim Salihreisoğlu**
- [LinkedIn](https://www.linkedin.com/in/ibrahim-salihreiso%C4%9Flu-ab931a260/?isSelfProfile=true)
