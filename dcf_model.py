import pandas as pd

# =========================================================
# 1. BASE CASE FORECAST DATA
# Financial values are in RM million
# =========================================================

forecast_data = {
    "Year": [2026, 2027, 2028, 2029],

    "Revenue": [117.27, 172.00, 193.00, 211.00],

    "EBITDA": [29.83, 47.00, 65.00, 74.00],

    "EBIT": [17.39, 34.40, 46.20, 54.90],

    "CAPEX": [14.31, 87.60, 22.30, 22.90]
}

# Create Pandas DataFrame
dcf = pd.DataFrame(forecast_data)

# =========================================================
# 2. DEPRECIATION & AMORTISATION
#
# Formula:
# D&A = EBITDA - EBIT
# =========================================================

dcf["D&A"] = (
        dcf["EBITDA"] - dcf["EBIT"]
).round(2)

# =========================================================
# 3. TAX & NOPAT
#
# NOPAT = EBIT × (1 - Tax Rate)
# We are using 24% as our modelling assumption.
# =========================================================

tax_rate = 0.24

dcf["Tax"] = (
        dcf["EBIT"] * tax_rate
).round(2)

dcf["NOPAT"] = (
        dcf["EBIT"] * (1 - tax_rate)
).round(2)

# =========================================================
# 4. FORECAST OPERATING WORKING CAPITAL
#
# FY2026 Operating Working Capital:
# RM69.29m
#
# FY2026 Revenue:
# RM117.27m
#
# We use FY2026 WC / Revenue as our base-case assumption.
# =========================================================

wc_percent_revenue = 69.29 / 117.27

dcf["Working_Capital"] = (
        dcf["Revenue"] * wc_percent_revenue
).round(2)

# =========================================================
# 5. CHANGE IN WORKING CAPITAL
#
# .diff() calculates:
# Current year WC - Previous year WC
# =========================================================

dcf["Change_WC"] = (
    dcf["Working_Capital"].diff()
).round(2)

# FY2026 cannot be calculated using .diff()
# because FY2025 isn't in this DataFrame.
#
# We already calculated FY2026 change in WC manually:
# RM3.19m

dcf.loc[
    dcf["Year"] == 2026,
    "Change_WC"
] = 3.19

# =========================================================
# 6. FREE CASH FLOW TO FIRM
#
# FCFF =
# NOPAT
# + D&A
# - CAPEX
# - Change in Working Capital
# =========================================================

dcf["FCFF"] = (
        dcf["NOPAT"]
        + dcf["D&A"]
        - dcf["CAPEX"]
        - dcf["Change_WC"]
).round(2)

# ===============================================
# 7. DISCOUNT FDFF TO PRESENT VALUE
# ===============================================

wacc = 0.10

# Forecast year number
dcf["Forecast_Year"] = dcf["Year"] - 2026
# Discount factor
dcf["Discount_Factor"] = (
    1 / ((1 + wacc) ** dcf["Forecast_Year"])
).round(4)
# Present value of FCFF
dcf["PV_FCFF"] = (
    dcf["FCFF"] * dcf["Discount_Factor"]
).round(2)

print("\nDISCOUNTED CASH FLOW")

print(
    dcf[
        [
            "Year",
            "FCFF",
            "Forecast_Year",
            "Discount_Factor",
            "PV_FCFF",
        ]
    ]
)

# =========================================================
# 8. TERMINAL VALUE
# =========================================================

terminal_growth = 0.03

fcff_2029 = dcf.loc[
    dcf["Year"] == 2029,
    "FCFF",
].iloc[0]

terminal_value = (
    fcff_2029 * (1 + terminal_growth)
    / (wacc - terminal_growth)
)

print("\nTERMINAL VALUE")
print("FY2029 FCFF:", round(fcff_2029, 2))
print("Terminal Growth:", terminal_growth)
print("Terminal Value:", round(terminal_value, 2))
# =========================================================
# 7. DISPLAY FINAL DCF FORECAST
# =========================================================

print("\nCPE TECHNOLOGY - DCF BASE CASE")
print("=" * 70)

print(
    dcf[
        [
            "Year",
            "Revenue",
            "EBITDA",
            "EBIT",
            "D&A",
            "Tax",
            "NOPAT",
            "CAPEX",
            "Working_Capital",
            "Change_WC",
            "FCFF"
        ]
    ]
)

discount_factor_2029 = dcf.loc[
    dcf["Year"] == 2029,
    "Discount_Factor",
].iloc[0]

pv_terminal_value = (
    terminal_value * discount_factor_2029
)

print(
    "PV of Termina Value:",
    round(pv_terminal_value, 2)
)

# =========================================================
# 9.ENTERPRISE VALUE
# =========================================================

# Only future forecast years : 2027-2029
pv_forecast_fcff = dcf.loc[
    dcf["Year"] > 2026,
    "PV_FCFF"
].sum()

enterprise_value_dcf = (
    pv_forecast_fcff + pv_terminal_value
)

print("\nDCF ENTERPRISE VALUE")
print("PV Forecast FCFF:", round(pv_forecast_fcff, 2))
print("PV Terminal Value:", round(pv_terminal_value, 2))
print("Enterprise Value:", round(enterprise_value_dcf, 2))

# =========================================================
# 10. EQUITY VALUE
# =========================================================

net_cash = 201.02

equity_value = (
    enterprise_value_dcf + net_cash
)

print("\nEQUITY VALUE")
print("Enterprise Value:", round(enterprise_value_dcf, 2))
print("Net Cash:", round(net_cash, 2))
print("Equity Value:", round(equity_value, 2))

# =========================================================
# 11. FAIR VALUE PER SHARE
# =========================================================

shares_outstanding = 671.31

fair_value_per_share = (
    equity_value / shares_outstanding
)

print("\nCPE DCF FAIR VALUE")
print("Equity Value: RM", round(equity_value, 2), "million")
print("Shares Outstanding:", round(shares_outstanding, 2), "million")
print("Fair Value per Share: RM", round(fair_value_per_share, 2))

market_price = 1.16

upside_downside = (
    (fair_value_per_share / market_price) - 1
) * 100

print("Market Price: RM", market_price)
print(
    "Upside / Downside:",
    round(upside_downside, 2),
    "%"
)

# =========================================================
# 12. DCF SENSITIVITY ANALYSIS
# =========================================================

wacc_values = [0.09, 0.10, 0.11]
growth_values = [0.02, 0.03, 0.04]

sensitivity_results = []

for growth_test in growth_values:

    row = []

    for wacc_test in wacc_values:

        # Calculate Terminal Value
        terminal_value_test = (
                fcff_2029
                * (1 + growth_test)
                / (wacc_test - growth_test)
        )

        # Calculate present value of forecast FCFF
        pv_fcff_test = 0

        for _, data_row in dcf[dcf["Year"] > 2026].iterrows():
            year_number = data_row["Year"] - 2026

            pv_fcff_test += (
                    data_row["FCFF"]
                    / ((1 + wacc_test) ** year_number)
            )

        # Discount Terminal Value back to present value
        pv_terminal_test = (
                terminal_value_test
                / ((1 + wacc_test) ** 3)
        )

        # Enterprise Value
        ev_test = (
                pv_fcff_test
                + pv_terminal_test
        )

        # Equity Value
        equity_test = (
                ev_test
                + net_cash
        )

        # Fair Value Per Share
        fair_value_test = (
                equity_test
                / shares_outstanding
        )

        row.append(
            round(fair_value_test, 2)
        )

    sensitivity_results.append(row)

# Create sensitivity table
sensitivity = pd.DataFrame(
    sensitivity_results,

    index=[
        "2% Growth",
        "3% Growth",
        "4% Growth"
    ],

    columns=[
        "9% WACC",
        "10% WACC",
        "11% WACC"
    ]
)

print("\nDCF SENSITIVITY ANALYSIS")
print(sensitivity)
# =========================================================
# 8. DISPLAY FCFF ONLY
# =========================================================

print("\nCPE FCFF FORECAST")
print("=" * 70)

print(
    dcf[
        [
            "Year",
            "NOPAT",
            "D&A",
            "CAPEX",
            "Change_WC",
            "FCFF"
        ]
    ]
)


# =========================================================
# 13. WORKING CAPITAL
# =========================================================

wc_assumptions  = [0.40, 0.50, 0.5908]

revenue_2026 = 117.27
revenue_2027 = 172.00

nopat_2027 = 26.14
da_2027 = 12.60
capex_2027 = 87.60

for wc_test in wc_assumptions:

    wc_2026_test = revenue_2026 * wc_test

    wc_2027_test = revenue_2027 * wc_test

    change_wc_test = (
        wc_2027_test - wc_2026_test
    )

    fcff_2027_test = (
        nopat_2027
        + da_2027
        - capex_2027
        - change_wc_test
    )

    print("\n------------------------------------")

    print(
        "Working Capital:",
        round(wc_test * 100, 2),
        "%"
    )

    print(
        "FY2027 Working Capital:",
        round(wc_2027_test, 2),
    )

    print(
        "FY2027 Change WC:",
        round(change_wc_test, 2)
    )

    print(
        "FY2027 FCFF:",
        round(fcff_2027_test, 2)
    )

# =========================================================
# 14. FY2027 CAPEX SENSITIVITY
# =========================================================

scenarios = {
    "Reference": {
        "capex_2027": 87.60,
        "wc_ratio": 0.5908,
        "wacc": 0.11,
        "terminal_growth": 0.02
    },

    "Lower Investment": {
        "capex_2027": 70.00,
        "wc_ratio": 0.50,
        "wacc": 0.10,
        "terminal_growth": 0.03
    },

    "Optimistic": {
        "capex_2027": 50.00,
        "wc_ratio": 0.40,
        "wacc": 0.09,
        "terminal_growth": 0.04
    }
}

scenario_results = []

for scenario_name, assumptions in scenarios.items():
    capex_test = assumptions["capex_2027"]
    wc_ratio_test = assumptions["wc_ratio"]
    wacc_test = assumptions["wacc"]
    growth_test = assumptions["terminal_growth"]

    # -----------------------------------------------------
    # FY2027 Working Capital
    # -----------------------------------------------------

    wc_2026_test = 117.27 * wc_ratio_test
    wc_2027_test = 172.00 * wc_ratio_test

    change_wc_2027_test = (
            wc_2027_test - wc_2026_test
    )

    # -----------------------------------------------------
    # FY2027 FCFF
    # -----------------------------------------------------

    fcff_2027_test = (
            26.14
            + 12.60
            - capex_test
            - change_wc_2027_test
    )

    # Keep FY2028 and FY2029 FCFF unchanged for now
    fcff_2028_test = 19.20
    fcff_2029_test = 27.29

    # -----------------------------------------------------
    # Discount FCFF
    # -----------------------------------------------------

    pv_2027 = (
            fcff_2027_test
            / ((1 + wacc_test) ** 1)
    )

    pv_2028 = (
            fcff_2028_test
            / ((1 + wacc_test) ** 2)
    )

    pv_2029 = (
            fcff_2029_test
            / ((1 + wacc_test) ** 3)
    )

    # -----------------------------------------------------
    # Terminal Value
    # -----------------------------------------------------

    terminal_value_test = (
            fcff_2029_test
            * (1 + growth_test)
            / (wacc_test - growth_test)
    )

    pv_terminal_test = (
            terminal_value_test
            / ((1 + wacc_test) ** 3)
    )

    # -----------------------------------------------------
    # Enterprise Value and Equity Value
    # -----------------------------------------------------

    enterprise_value_test = (
            pv_2027
            + pv_2028
            + pv_2029
            + pv_terminal_test
    )

    equity_value_test = (
            enterprise_value_test
            + net_cash
    )

    # -----------------------------------------------------
    # Fair Value Per Share
    # -----------------------------------------------------

    fair_value_test = (
            equity_value_test
            / shares_outstanding
    )

    upside_test = (
                          (fair_value_test / market_price) - 1
                  ) * 100

    # Save each scenario result
    scenario_results.append({
        "Scenario": scenario_name,
        "CAPEX_2027": round(capex_test, 2),
        "WC_Ratio_Percent": round(wc_ratio_test * 100, 2),
        "WACC_Percent": round(wacc_test * 100, 2),
        "Terminal_Growth_Percent": round(growth_test * 100, 2),
        "Change_WC_2027": round(change_wc_2027_test, 2),
        "FCFF_2027": round(fcff_2027_test, 2),
        "Fair_Value": round(fair_value_test, 2),
        "Upside_Downside_Percent": round(upside_test, 2)
    })

# Create scenario table after the loop finishes
scenario_table = pd.DataFrame(scenario_results)

print("\nCPE DCF SCENARIO ANALYSIS")
print("=" * 100)

print(scenario_table.to_string(index=False))