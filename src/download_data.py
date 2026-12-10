"""Download the yearly Price Paid Data files into data/raw.

Run from the project root:  python -m src.download_data
Years that are already downloaded are skipped.
"""
import logging
import urllib.request

from src.config import DOWNLOAD_BASE_URL, FIRST_YEAR, LAST_YEAR, RAW_DIR

log = logging.getLogger(__name__)


def already_downloaded(year: int) -> bool:
    """True if any file for this year exists, including split files like pp-2016-part1.csv."""
    return any(RAW_DIR.glob(f"pp-{year}*.csv"))


def download_year(year: int) -> None:
    url = f"{DOWNLOAD_BASE_URL}/pp-{year}.csv"
    target = RAW_DIR / f"pp-{year}.csv"
    temp = target.with_suffix(".part")
    log.info("Downloading %s", url)
    try:
        urllib.request.urlretrieve(url, temp)
    except Exception:
        temp.unlink(missing_ok=True)  # don't leave a half-written file behind
        raise
    temp.rename(target)
    log.info("Saved %s (%.0f MB)", target.name, target.stat().st_size / 1e6)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for year in range(FIRST_YEAR, LAST_YEAR + 1):
        if already_downloaded(year):
            log.info("%s already downloaded, skipping", year)
            continue
        download_year(year)


if __name__ == "__main__":
    main()
