import pandas as pd
import matplotlib.pyplot as plt

pd.set_option('display.max_columns', None)
# =========================================================
# 1. RAW FINANCIAL DATA
# =========================================================

data = {
    "Year": [2024, 2025, 2026],
    "Revenue": [90070, 129141, 117266],
    "Net_Profit": [11093, 23590, 17792],
    "Total_Assets": [343576, 351372, 355506],
    "Total_Equity": [313919, 328275, 334363],
    "Total_Liabilities": [29657, 23097, 21143],
    "EPS": [1.85, 3.51, 2.65],
    "Operating_Cash_Flow": [None, 31104, 13542],
    "Capex": [None, 19526, 14305],
    "Share_Price": [None, None, 1.16],
    "Book_Value_Per_Share": [None, None, 0.50],
    "Share_Outstanding": [None, None, 671310],
    "Cash_Investment": [None, None, 203060],
    "Total_Debt": [None, None, 2040],
    "EBITDA": [20843, 36016, 29826]
}

# =========================================================
# 2. CREATE PANDAS DATAFRAME
# =========================================================

df = pd.DataFrame(data)



# =========================================================
# 3. PROFITABILITY CALCULATIONS
# =========================================================

# Net Profit Margin
df["Net_Profit_Margin"] = (
        (df["Net_Profit"] / df["Revenue"]) * 100
).round(2)

# Return on Equity
df["ROE"] = (
        (df["Net_Profit"] / df["Total_Equity"]) * 100
).round(2)

# Return on Assets
df["ROA"] = (
        (df["Net_Profit"] / df["Total_Assets"]) * 100
).round(2)

# =========================================================
# 4. GROWTH CALCULATIONS
# =========================================================

# Revenue Growth
df["Revenue_Growth"] = (
        df["Revenue"].pct_change() * 100
).round(2)

# Net Profit Growth
df["Net_Profit_Growth"] = (
        df["Net_Profit"].pct_change() * 100
).round(2)

# =========================================================
# 5. BALANCE SHEET ANALYSIS
# =========================================================

df["Liabilities_to_Equity"] = (
        (df["Total_Liabilities"] / df["Total_Equity"]) * 100
).round(2)

# =========================================================
# 6. CASH FLOW ANALYSIS
# =========================================================

# Free Cash Flow
df["Free_Cash_Flow"] = (
        df["Operating_Cash_Flow"] - df["Capex"]
)

# Operating Cash Conversion
df["Cash_Conversion"] = (
        (df["Operating_Cash_Flow"] / df["Net_Profit"]) * 100
).round(2)

# =========================================================
# 7. ANALYST VIEW
# =========================================================

analysis = df[
    [
        "Year",
        "Revenue_Growth",
        "Net_Profit_Growth",
        "Net_Profit_Margin",
        "ROE",
        "ROA",
        "Liabilities_to_Equity",
        "Free_Cash_Flow",
        "Cash_Conversion"
    ]
]

print("\nCPE FINANCIAL ANALYSIS")
print(analysis)

# =========================================================
# 8. FIND BEST PROFIT YEAR
# =========================================================

best_profit_year = df.loc[df["Net_Profit"].idxmax()]

print("\nBest Profit Year:")
print("Year:", int(best_profit_year["Year"]))
print("Net Profit:", best_profit_year["Net_Profit"])
print("ROE:", best_profit_year["ROE"])

# =========================================================
# 9. CHART 1 - FINANCIAL PERFORMANCE
# =========================================================

plt.plot(
    df["Year"],
    df["Revenue"],
    marker="o",
    label="Revenue"
)

plt.plot(
    df["Year"],
    df["Net_Profit"],
    marker="o",
    label="Net Profit"
)

plt.title("CPE Technology Financial Performance")
plt.xlabel("Financial Year")
plt.ylabel("RM '000")
plt.legend()
plt.grid(True)

plt.show()

# =========================================================
# 10. CHART 2 - PROFITABILITY
# =========================================================

plt.plot(
    df["Year"],
    df["Net_Profit_Margin"],
    marker="o",
    label="Net Profit Margin"
)

plt.plot(
    df["Year"],
    df["ROE"],
    marker="o",
    label="ROE"
)

plt.plot(
    df["Year"],
    df["ROA"],
    marker="o",
    label="ROA"
)

plt.title("CPE Technology Profitability")
plt.xlabel("Financial Year")
plt.ylabel("Percentage (%)")
plt.legend()
plt.grid(True)

plt.show()

# =========================================================
# 11. CHART 3 - CASH FLOW
# =========================================================

plt.plot(
    df["Year"],
    df["Operating_Cash_Flow"],
    marker="o",
    label="Operating Cash Flow"
)

plt.plot(
    df["Year"],
    df["Capex"],
    marker="o",
    label="Capex"
)

plt.plot(
    df["Year"],
    df["Free_Cash_Flow"],
    marker="o",
    label="Free Cash Flow"
)

plt.title("CPE Technology Cash Flow")
plt.xlabel("Financial Year")
plt.ylabel("RM '000")
plt.xticks(df["Year"])
plt.legend()
plt.grid(True)

plt.show()

# P/E
df["EPS_RM"] = df["EPS"] / 100

df["PE_Ratio"] = (
    df["Share_Price"] / df["EPS_RM"]
).round(2)

print(
    df[
        [
        "Year",
        "Share_Price",
        "EPS",
        "EPS_RM",
        "PE_Ratio"
        ]
    ]

)

# P/B ratio

df["PB_Ratio"] = (
    df["Share_Price"] / df["Book_Value_Per_Share"]
).round(2)

print(
    df[
        [
            "Year",
            "Share_Price",
            "EPS_RM",
            "PE_Ratio",
            "Book_Value_Per_Share",
            "PB_Ratio"
        ]
    ]
)

# Calculate Market Cap

df["Market_Cap"] = (
    df["Share_Price"] * df["Share_Outstanding"]
).round(2)

# Market Cap = RM778.72 million
# Net Cash
df["Net_Cash"] = (
    df["Cash_Investment"] - df["Total_Debt"]
).round(2)

# Enterprise Value
# Formula
# EV = Market Cap + Debt - Cash / because CPE is net cash:
#  EV = MARKET CAP - NET CASH

df["Enterprise_Value"] = (
    df["Market_Cap"]
    + df["Total_Debt"]
    - df["Cash_Investment"]
).round(2)

# Calculation EV/EBITDA
df["EV_EBITDA"] = (
    df["Enterprise_Value"] / df["EBITDA"]
).round(2)

valuation = df[
    [
        "Year",
        "Share_Price",
        "PE_Ratio",
        "PB_Ratio",
        "Market_Cap",
        "Net_Cash",
        "Enterprise_Value",
        "EBITDA",
        "EV_EBITDA"
    ]
]
print("\nCPE VALUATION")
print(valuation)

# =========================================================
# 12. EXPORT FOR POWER BI
# =========================================================

df.to_csv(
    "CPE_Equity_Analysis.csv",
    index=False
)

print("\nCPE analysis exported successfully.")