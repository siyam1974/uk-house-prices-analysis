"""Shared settings for the Price Paid Data pipeline."""
from pathlib import Path

# Folders, worked out from where this file lives so the scripts run from anywhere
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DOCS_DIR = PROJECT_ROOT / "docs"

CLEAN_FILE = PROCESSED_DIR / "price_paid_clean.parquet"
REPORT_FILE = DOCS_DIR / "cleaning_report.md"

# Years to download and analyse
FIRST_YEAR = 2016
LAST_YEAR = 2025

DOWNLOAD_BASE_URL = (
    "http://prod.publicdata.landregistry.gov.uk.s3-website-eu-west-1.amazonaws.com"
)

# The raw files have no header row, so the names come from the Land Registry guidance
RAW_COLUMNS = [
    "transaction_id", "price", "date_of_transfer", "postcode",
    "property_type", "old_new", "duration", "paon", "saon", "street",
    "locality", "town_city", "district", "county",
    "ppd_category", "record_status",
]

# Columns kept for analysis. House numbers and street names are left out:
# the analysis works at postcode and district level, so they aren't needed.
KEEP_COLUMNS = [
    "transaction_id", "price", "date_of_transfer", "postcode",
    "property_type", "old_new", "duration",
    "town_city", "district", "county", "ppd_category",
]

# Sales below this price are treated as non-market transfers or errors
MIN_PRICE = 10_000

PROPERTY_TYPES = {
    "D": "Detached",
    "S": "Semi-detached",
    "T": "Terraced",
    "F": "Flat/Maisonette",
    "O": "Other",
}
DURATIONS = {"F": "Freehold", "L": "Leasehold"}
