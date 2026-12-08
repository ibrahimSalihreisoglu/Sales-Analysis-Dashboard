"""Validate the source Excel workbooks used by the Power BI sales dashboard.

This intentionally checks workbook integrity and reports schema/volume without
assuming business rules that are not documented in the repository.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
WORKBOOKS = (
    "2022_datasi.xlsx",
    "2023_datasi.xlsx",
    "musteriler.xlsx",
    "kategoriler.xlsx",
    "bolge_tablosu.xlsx",
)


def inspect_workbook(path: Path) -> dict:
    if not path.is_file():
        raise FileNotFoundError(f"Required workbook not found: {path.name}")
    if path.stat().st_size == 0:
        raise ValueError(f"Workbook is empty: {path.name}")

    book = pd.ExcelFile(path, engine="openpyxl")
    sheets = []
    for sheet_name in book.sheet_names:
        frame = pd.read_excel(book, sheet_name=sheet_name)
        duplicate_columns = frame.columns[frame.columns.duplicated()].astype(str).tolist()
        if duplicate_columns:
            raise ValueError(
                f"{path.name}/{sheet_name} has duplicate columns: {duplicate_columns}"
            )
        if frame.empty:
            raise ValueError(f"{path.name}/{sheet_name} contains no data rows")
        sheets.append({
            "sheet": sheet_name,
            "rows": int(len(frame)),
            "columns": int(len(frame.columns)),
            "column_names": [str(column) for column in frame.columns],
            "duplicate_rows": int(frame.duplicated().sum()),
            "missing_cells": int(frame.isna().sum().sum()),
        })
    if not sheets:
        raise ValueError(f"No worksheets found in {path.name}")
    return {
        "file": path.name,
        "size_bytes": path.stat().st_size,
        "sheets": sheets,
    }


def main() -> None:
    reports = [inspect_workbook(ROOT / name) for name in WORKBOOKS]
    output = ROOT / "workbook_validation.json"
    output.write_text(json.dumps(reports, ensure_ascii=False, indent=2), encoding="utf-8")
    for report in reports:
        print(f"OK {report['file']} ({report['size_bytes']:,} bytes)")
        for sheet in report["sheets"]:
            print(
                f"  - {sheet['sheet']}: {sheet['rows']:,} rows x "
                f"{sheet['columns']} columns; "
                f"{sheet['missing_cells']:,} missing cells; "
                f"{sheet['duplicate_rows']:,} duplicate rows"
            )
    print(f"Validation report written to {output.name}")


if __name__ == "__main__":
    main()
