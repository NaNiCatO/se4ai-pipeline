"""Stage 2: clean -- fix types and drop rows we cannot trust."""
import pandas as pd


def clean_sales(df: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy of the raw sales.

    Guarantees for the next stage:
      * sold_date is a datetime column
      * sqft has no missing values
      * rows with an obviously wrong price (<= 10,000) are removed
    """
    df = df.copy()
    # The 2026 export adds a time and UTC offset ("2026-02-23T10:30:00+07:00");
    # ISO8601 reads both formats, and utc=True gives one consistent timezone.
    df["sold_date"] = pd.to_datetime(df["sold_date"], format="ISO8601", utc=True)
    df = df[df["price"] > 10_000]  # drop obvious data-entry errors (price typos)
    # sqft is the strongest price signal, so a guessed value would be a guessed
    # feature; the 2026 export has some blanks, and we drop those rows instead.
    df = df.dropna(subset=["sqft"])
    return df
