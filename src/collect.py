
from pathlib import Path

import pandas as pd
from google_play_scraper import Sort, reviews


ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT_DIR / "data" / "raw"

APP_ID = "com.facebook.katana"
REVIEW_COUNT = 1000


def collect_reviews(count: int = REVIEW_COUNT) -> pd.DataFrame:
    """Collect Facebook app reviews from Google Play."""

    result, _ = reviews(
        APP_ID,
        lang="en",
        country="us",
        sort=Sort.NEWEST,
        count=count
    )

    if not result:
        raise RuntimeError("No reviews were collected.")

    df = pd.DataFrame(result)

    df = df[["reviewId", "content", "score", "at"]]

    df = df.rename(columns={
        "reviewId": "review_id",
        "content": "review",
        "score": "rating",
        "at": "review_date"
    })

    return df


def save_reviews(df: pd.DataFrame) -> Path:
    """Save collected reviews as a CSV file."""

    RAW_DIR.mkdir(parents=True, exist_ok=True)

    output_path = RAW_DIR / "reviews_latest.csv"

    df.to_csv(
        output_path,
        index=False,
        encoding="utf-8"
    )

    return output_path


def main():
    print("Collecting Facebook reviews...")

    df = collect_reviews()
    output_path = save_reviews(df)

    print(f"Reviews collected: {len(df)}")
    print(f"Dataset saved to: {output_path}")


if __name__ == "__main__":
    main()
