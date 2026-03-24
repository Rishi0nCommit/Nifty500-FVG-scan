import pandas as pd
import yfinance as yf

# Load tickers
with open("stocks.txt") as f:
    stocks = [line.strip() + ".NS" for line in f if line.strip()]

print(f"Scanning {len(stocks)} stocks...")

# Download data
data = yf.download(
    tickers=stocks,
    period="20d",
    interval="1d",
    group_by="ticker",
    progress=False
)

results = []

for ticker in stocks:

    try:
        df = data[ticker].dropna()

        if len(df) < 10:
            continue

        # Scan last 5 days
        for i in range(len(df) - 7, len(df) - 2):

            c1 = df.iloc[i]
            c2 = df.iloc[i + 1]
            c3 = df.iloc[i + 2]

            # Conditions
            cond1 = c1["Close"] > c1["Open"]

            cond2 = (c1["Close"] - c1["Open"]) / c1["Open"] > 0.02

            cond3 = c2["Close"] > c1["High"]

            cond4 = c3["Low"] > c1["High"]

            current_close = df.iloc[-1]["Close"]

            cond5 = current_close > c1["High"]

            if cond1 and cond2 and cond3 and cond4 and cond5:

                results.append({
                    "Ticker": ticker.replace(".NS", ""),
                    "C1 Date": df.index[i].date(),
                    "C3 Date": df.index[i+2].date(),
                    "Breakout Level": round(c1["High"],2),
                    "Close": round(current_close,2)
                })

                break

    except Exception:
        continue


# Output
if results:

    result_df = pd.DataFrame(results)

    print("\nPattern detected:\n")
    print(result_df)

    result_df.to_csv("results.csv", index=False)

else:
    print("\nNo patterns found.")
