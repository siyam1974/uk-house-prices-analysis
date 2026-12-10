# UK house prices analysis

End-to-end analysis of HM Land Registry Price Paid Data for England and Wales, 2016 to 2025, using Python, PostgreSQL and Power BI.

The project looks at how prices and sales volumes have changed across regions, London boroughs and property types through the pandemic, the stamp duty holiday and the 2022-23 interest rate rises. See the [project brief](docs/project_brief.md) for the full set of questions and scope.

## Data

[HM Land Registry Price Paid Data](https://www.gov.uk/government/statistical-data-sets/price-paid-data-downloads): about 10.2 million property sales from 2016 to 2025. Column definitions and codes are in the [data dictionary](docs/data_dictionary.md).

The raw data isn't stored in this repository because the files are too large. They can be downloaded from the link above.

## Project structure

```
data/raw/        raw yearly CSV files (not in Git)
data/processed/  cleaned data (not in Git)
docs/            project brief and data dictionary
notebooks/       exploration and analysis notebooks
sql/             database schema and analysis queries
src/             Python pipeline code
dashboard/       Power BI report
```
## How to run

```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m src.download_data   # downloads 2016-2025 into data/raw
python -m src.clean           # cleans the data, writes data/processed and docs/cleaning_report.md
pytest                        # runs the tests
```

## Licence and attribution

Contains HM Land Registry data © Crown copyright and database right 2026. This data is licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

The code in this repository is licensed under the MIT License.
