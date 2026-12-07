"""Summarize USDT activity for USDT Token Group G from an Etherscan token transfer export.

Usage:
    python analysis/summarize_transfers.py

Reads data/etherscan_token_transfers_0x82e1d4dd.csv and writes summary tables to output/.
"""

from pathlib import Path

import pandas as pd

SUBJECT = "0x82e1d4ddd636857ebcf6a0e74b9b0929c158d7fb"
COMPLAINT_AMOUNT = 87_464_642.259005
TEST_MAX = 200  # small "test" transfer threshold, in USDT
TEST_WINDOW_MIN = 15  # minutes between a test transfer and the larger transfer

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "etherscan_token_transfers_0x82e1d4dd.csv"
OUT = ROOT / "output"


def load() -> pd.DataFrame:
    df = pd.read_csv(DATA)
    df["From"] = df["From"].str.lower()
    df["To"] = df["To"].str.lower()
    df["DateTime (UTC)"] = pd.to_datetime(df["DateTime (UTC)"])
    return df


def counterparties(usdt: pd.DataFrame, direction: str) -> pd.DataFrame:
    if direction == "in":
        rows, key = usdt[usdt["To"] == SUBJECT], "From"
    else:
        rows, key = usdt[usdt["From"] == SUBJECT], "To"
    return (
        rows.groupby(key)
        .agg(
            transfers=("TokenValue", "size"),
            total_usdt=("TokenValue", "sum"),
            median_usdt=("TokenValue", "median"),
            first_utc=("DateTime (UTC)", "min"),
            last_utc=("DateTime (UTC)", "max"),
        )
        .sort_values("total_usdt", ascending=False)
        .reset_index()
        .rename(columns={key: "counterparty"})
    )


def test_transfers(usdt: pd.DataFrame) -> pd.DataFrame:
    """Pair small transfers with a larger transfer between the same two addresses shortly after."""
    pairs = []
    usdt = usdt.sort_values("DateTime (UTC)")
    small = usdt[(usdt["TokenValue"] > 0) & (usdt["TokenValue"] <= TEST_MAX)]
    for _, t in small.iterrows():
        window = usdt[
            (usdt["From"] == t["From"])
            & (usdt["To"] == t["To"])
            & (usdt["DateTime (UTC)"] > t["DateTime (UTC)"])
            & (usdt["DateTime (UTC)"] <= t["DateTime (UTC)"] + pd.Timedelta(minutes=TEST_WINDOW_MIN))
            & (usdt["TokenValue"] >= 100_000)
        ]
        if not window.empty:
            m = window.iloc[0]
            pairs.append(
                {
                    "direction": "in" if t["To"] == SUBJECT else "out",
                    "counterparty": t["From"] if t["To"] == SUBJECT else t["To"],
                    "test_utc": t["DateTime (UTC)"],
                    "test_usdt": t["TokenValue"],
                    "test_tx": t["Transaction Hash"],
                    "main_utc": m["DateTime (UTC)"],
                    "main_usdt": m["TokenValue"],
                    "main_tx": m["Transaction Hash"],
                    "minutes_apart": round((m["DateTime (UTC)"] - t["DateTime (UTC)"]).total_seconds() / 60, 1),
                }
            )
    return pd.DataFrame(pairs)


def zero_value_lookalikes(usdt: pd.DataFrame) -> pd.DataFrame:
    """Zero-value outbound USDT transfers whose recipient shares the first 3 and last 4
    hex characters with a real recipient of this address (address poisoning pattern)."""
    out = usdt[usdt["From"] == SUBJECT]
    real = out[out["TokenValue"] > 0]["To"].unique()
    zero = out[out["TokenValue"] == 0].copy()

    def match(addr: str) -> str:
        for r in real:
            if r != addr and r[2:5] == addr[2:5] and r[-4:] == addr[-4:]:
                return r
        return ""

    zero["imitates"] = zero["To"].apply(match)
    return zero[["Transaction Hash", "DateTime (UTC)", "To", "TokenValue", "imitates"]]


def main() -> None:
    OUT.mkdir(exist_ok=True)
    df = load()
    usdt = df[df["TokenSymbol"] == "USDT"]
    spam = df[df["TokenSymbol"] != "USDT"]

    inflow = usdt[usdt["To"] == SUBJECT]["TokenValue"].sum()
    outflow = usdt[usdt["From"] == SUBJECT]["TokenValue"].sum()
    net = inflow - outflow

    print(f"USDT inflows : {len(usdt[usdt['To'] == SUBJECT]):>5} transfers  {inflow:,.6f}")
    print(f"USDT outflows: {len(usdt[usdt['From'] == SUBJECT]):>5} transfers  {outflow:,.6f}")
    print(f"Net USDT     : {net:,.6f}")
    print(f"Complaint    : {COMPLAINT_AMOUNT:,.6f}  match={abs(net - COMPLAINT_AMOUNT) < 1e-6}")
    print(f"USDT activity: {usdt['DateTime (UTC)'].min()} to {usdt['DateTime (UTC)'].max()} UTC")
    print(f"Non-USDT (spam/airdrop) transfers excluded: {len(spam)}")

    counterparties(usdt, "in").to_csv(OUT / "inflow_counterparties.csv", index=False)
    counterparties(usdt, "out").to_csv(OUT / "outflow_counterparties.csv", index=False)
    test_transfers(usdt).to_csv(OUT / "test_transfer_pairs.csv", index=False)
    zero_value_lookalikes(usdt).to_csv(OUT / "zero_value_lookalike_transfers.csv", index=False)
    spam[["DateTime (UTC)", "From", "TokenName", "TokenSymbol"]].to_csv(OUT / "excluded_spam_tokens.csv", index=False)
    print(f"Wrote summary tables to {OUT}")


if __name__ == "__main__":
    main()
