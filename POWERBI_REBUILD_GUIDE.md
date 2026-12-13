# Power BI Rebuild Guide

This guide documents how to rebuild the published Sales Analysis Dashboard from the source files in this repository. The editable `.pbix` file is not currently included, so the steps below are a reproducibility guide rather than a claim that the original Power BI model has been reconstructed.

## 1. Source workbooks

Import these files from the repository into Power BI Desktop:

- `2022_datasi.xlsx`
- `2023_datasi.xlsx`
- `musteriler.xlsx`
- `kategoriler.xlsx`
- `bolge_tablosu.xlsx`

Use **Home → Get data → Excel workbook**. In Power Query, inspect the sheet/table names and column types before applying transformations. The repository's `validate_workbooks.py` script produces `workbook_validation.json` with each sheet's column names, row count, missing-cell count and duplicate-row count.

## 2. Prepare the sales fact table

1. Import the 2022 and 2023 sales sheets.
2. Confirm that both years have the same business columns and compatible data types.
3. Add a year/source-year column to each query if the source does not already contain one.
4. Append the two annual queries into one sales fact table.
5. Set dates to Date, quantities to Whole Number, and monetary values to Fixed Decimal/Currency as appropriate.
6. Check null keys, duplicate transaction identifiers and unexpected negative values before loading.

Do not append the customer, category or region lookup workbooks into the fact table. Keep them as separate dimensions where their keys support a one-to-many relationship.

## 3. Model relationships

Build a star-style model where possible:

- Sales fact → Customer lookup using the actual customer key present in both workbooks.
- Sales fact → Category lookup using the actual category/product key present in both workbooks.
- Sales fact → Region lookup using the actual region key present in both workbooks.
- Sales fact → Calendar table using the sales date.

Use one-to-many relationships from dimensions to the sales fact, single-direction filtering by default, and verify that each dimension key is unique before creating the relationship. Do not guess key column names: select the matching columns after inspecting the workbook schemas.

## 4. Calendar table

Create a calendar table covering the minimum and maximum sales dates. Mark it as the model's date table and relate its date column to the sales fact date. Include Year, Month Number, Month Name and Year-Month fields. Sort Month Name by Month Number and Year-Month chronologically.

## 5. Core measures

Create measures only after identifying the actual sales amount, transaction/order identifier, customer identifier and quantity columns in the imported fact table. Replace the bracketed placeholders below with the real table and column names from the workbook.

```DAX
Total Sales =
SUM ( 'Sales'[<SalesAmountColumn>] )

Total Transactions =
DISTINCTCOUNT ( 'Sales'[<TransactionIDColumn>] )

Total Customers =
DISTINCTCOUNT ( 'Sales'[<CustomerIDColumn>] )

Total Quantity =
SUM ( 'Sales'[<QuantityColumn>] )

Average Transaction Value =
DIVIDE ( [Total Sales], [Total Transactions] )
```

These are templates, not ready-to-run measures until the placeholders are replaced.

## 6. Report pages and visuals

Recreate the published report's visible analysis areas:

- KPI cards: Total Sales, Total Transactions, Total Customers and Average Transaction Value.
- Monthly trend: line chart with Year-Month on the axis and Total Sales as the value.
- Product/category ranking: bar chart with category/product and Total Sales.
- Regional distribution: map only after validating region names/coordinates and geographic categorization.
- Category composition: bar or donut chart with category and Total Sales.
- Slicers: Year, Month, Category and Region.

Use consistent currency formatting and chronological sorting. Add descriptive titles and meaningful tooltip fields.

## 7. Validation before publishing

- Reconcile total sales by year against the source workbooks.
- Confirm customer, transaction and product counts after relationship creation.
- Check that slicers filter every intended visual.
- Verify that monthly trends sort by date rather than alphabetically.
- Compare the rebuilt report with the published report, but treat differences as unresolved until the source data and transformation logic have been reconciled.
- Save the working report as `Sales-Analysis-Dashboard.pbix` and add it to the repository only if the file size and repository policy allow it.

## Current limitation

The exact source workbook column names and the original Power BI data model have not been independently documented here. The validation script exposes workbook schemas; use its output to replace the placeholders and choose the actual relationship keys. No original DAX formula or business metric should be assumed from the screenshot alone.
