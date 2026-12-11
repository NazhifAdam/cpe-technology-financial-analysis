import pandas as pd
import matplotlib.pyplot as plt


# Pandas as PD

# RAW FINANCIAL DATA
data = {
    "Year": [2024,2025,2026],
    "Revenue": [90070, 129141, 117266],
    "Net_Profit": [11093, 23590, 17792],
    "Total_Assets": [343576, 351372, 355506],
    "Total_Equity": [313919, 328275, 334363],
    "Total_Liabilities": [29657, 23097, 21143],
    "EPS": [1.85, 3.51, 2.65],
    "Operating_Cash_Flow": [None, 31104, 13542],
    "Capex" : [None, 19526, 14305]
}

# 2. Create Data Frame
df = pd.DataFrame(data)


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
plt.xlabel("Financial Yeat")
plt.ylabel("RM '000")
plt.legend()
plt.grid(True)

plt.show()

# Profitability Chart
plt.plot(df["Year"], df["Net_Profit_Margin"], marker="o", label="Net Profit Margin")
plt.plot(df["Year"], df["ROE"], marker="o", label="ROE")
plt.plot(df["Year"], df["ROA"], marker="o", label="ROA")

plt.title("CPE Technology Profitability")
plt.xlabel("Financial Year")
plt.ylabel("Percentage (%)")
plt.legend()
plt.grid(True)

plt.show()

# Cash-flow chart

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
plt.legend()
plt.grid(True)

plt.show()

df.to_csv("CPE_Equity_Analysis.csv", index=False)

print("CPE analysisi exported successfully")
# operating cash flows
# Capex
# Free Cash Flow = operating cash flow - Capex

# Calculate Free Cash Flow
df["Free_Cash_Flow"] = (
    df["Operating_Cash_Flow"] - df["Capex"]
)
# Calculate Cash Conversion
df["Cash_Conversion"] = (
    (df["Operating_Cash_Flow"] / df["Net_Profit"]) * 100
).round(2)

# Show Cash Flow Analysis
cash_analysis = df[
    [
        "Year",
        "Net_Profit",
        "Operating_Cash_Flow",
        "Capex",
        "Free_Cash_Flow",
        "Cash_Conversion",
    ]
]
print(cash_analysis)
# Print AFTER creating Cash_Conversion


# Step 8: Operating Cash COnversion
df["Cash_conversion"] = (
    (df["Operating_Cash_Flow"] / df["Net_Profit"]) * 100
).round(2)

print(
    df[
        [
            "Year",
            "Net_Profit",
            "Operating_Cash_Flow",
            "Capex",
            "Cash_Conversion",
        ]
    ]
)

print(df)

#Calculate CPE'S Net Profit Margin
df["Net_Profit_Margin"] = ((df["Net_Profit"] / df["Revenue"]) * 100).round(2)

print(df)

#Revenue Growth
#pct is meaning current year- previous year / previous year
df["Revenue_Growth"] = df["Revenue"].pct_change() * 100
df["Revenue_Growth"] = df["Revenue_Growth"].round(2)

print(df)

# Net Profit Growth
df["Net_Profit_Growth"] = df["Net_Profit"].pct_change() * 100
df["Net_Profit_Growth"] = df["Net_Profit_Growth"].round(2)

print(df)

# Calculate ROE Net Profit / Shareholder's Equity
df["ROE"] = ((df["Net_Profit"] / df["Total_Equity"]) * 100).round(2)


print(df)

# ROA: Return on Assets
df["ROA"] = ((df["Net_Profit"] / df["Total_Assets"]) * 100).round(2)
print(df)

# Debt-to-Equity
df["Liabilities_to_Equity"] = (
    (df["Total_Liabilities"] / df["Total_Equity"]) * 100
).round(2)
print(df)

# Select only the analyst metrics
# idxmax() meaning find the row containing the highest value
# .loc[]meaning  give me that row
# best_profit_year = df.loc[df["Net_Profit"].idxmax()]
# basically means find the year with CPE highest net profit in our dataset and return that entire row
analysis = df[
    [
        "Year",
        "Revenue_Growth",
        "Net_Profit_Growth",
        "Net_Profit_Margin",
        "ROE",
        "ROA",
        "Liabilities_to_Equity",
    ]
]
print(analysis)

best_profit_year = df.loc[df["Net_Profit"].idxmax()]

print("\nBest Profit Year:")
print(best_profit_year["Year"])
print("Net Profit:", best_profit_year["Net_Profit"])
print("ROE:", best_profit_year["ROE"])

# The annual report confirms fy2026 operating cash flow was 13.542m while PPE purchases wew 14.305m
# CPE was investing in capacity

