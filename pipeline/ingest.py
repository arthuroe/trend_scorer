"""
Step 2: Ingestion script.

Pulls trend data for a fixed list of seed keywords using pytrends
(unofficial Google Trends API wrapper). Run standalone first to confirm
the data looks usable before building anything on top of it.
"""

from pytrends.request import TrendReq
import time
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Fixed seed list for MVP. Expand or swap categories later.
SEED_KEYWORDS = [
    "led strip lights",
    "posture corrector",
    "resistance bands",
    "portable blender",
    "phone camera lens kit",
]


def fetch_trend_data(keywords, timeframe="today 3-m"):
    """
    Pulls interest-over-time data for each keyword individually.
    pytrends allows up to 5 keywords per request when compared together,
    but we fetch one at a time here to keep scores independent and avoid
    relative-comparison skew between unrelated products.
    """
    pytrends = TrendReq(hl="en-US", tz=360)
    results = {}

    for kw in keywords:
        try:
            pytrends.build_payload([kw], timeframe=timeframe)
            df = pytrends.interest_over_time()

            if df.empty:
                logger.warning(f"No data returned for keyword: {kw}")
                continue

            results[kw] = df
            logger.info(f"Fetched {len(df)} data points for '{kw}'")

        except Exception as e:
            # Known failure modes: rate limiting (429), no data for keyword,
            # or transient network issues. Log and continue rather than crash
            # the whole run over one bad keyword.
            logger.error(f"Failed to fetch '{kw}': {e}")
            continue

        # pytrends is unofficial and rate-limits aggressively.
        # Space out requests to reduce the chance of a 429.
        time.sleep(2)

    return results


if __name__ == "__main__":
    data = fetch_trend_data(SEED_KEYWORDS)

    for keyword, df in data.items():
        print(f"\n--- {keyword} ---")
        print(df.tail())
        