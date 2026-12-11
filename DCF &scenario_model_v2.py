import pandas as pd

# =========================================================
# 1. CPE DCF SCENARIO MODEL V2
# Financial values are in RM milliondd
# =========================================================
scenarios = {
    "Bear": {
        "Revenue": [117.27, 150.00, 165.00, 178.00],
        "EBIT_Margin": [0.1483, 0.16, 0.18, 0.19],
        "DA": [12.44, 12.60, 16.00, 17.00],
        "CAPEX": [14.31, 87.60, 25.00, 25.00],
        "WC_Ratio": 0.5908,
        "WACC": 0.11,
        "Terminal_Growth": 0.02
    },

    "Base": {
        "Revenue": [117.27, 172.00, 193.00, 211.00],
        "EBIT_Margin": [0.1483, 0.20, 0.2394, 0.2602],
        "DA": [12.44, 12.60, 18.80, 19.10],
        "CAPEX": [14.31, 87.60, 22.30, 22.90],
        "WC_Ratio": 0.50,
        "WACC": 0.10,
        "Terminal_Growth": 0.03
    },

    "Bull": {
        "Revenue": [117.27, 180.00, 210.00, 235.00],
        "EBIT_Margin": [0.1483, 0.22, 0.26, 0.28],
        "DA": [12.44, 13.00, 19.50, 21.00],
        "CAPEX": [14.31, 70.00, 22.00, 23.00],
        "WC_Ratio": 0.40,
        "WACC": 0.09,
        "Terminal_Growth": 0.04
    }

}
# =========================================================
# 2. COMMON ASSUMPTIONS
# =========================================================

years = [2026, 2027, 2028, 2029]

tax_rate = 0.24
net_cash = 201.02
shares_outstanding = 671.31
market_price = 1.16

scenario_results = []
scenario_details = []

# =========================================================
# 3. CALCULATE EACH SCENARIO
# =========================================================

for scenario_name, assumptions in scenarios.items():
    model = pd.DataFrame({
        "Year": years,
        "Revenue": assumptions["Revenue"],
        "EBIT_Margin": assumptions["EBIT_Margin"],
        "D&A": assumptions["DA"],
        "CAPEX": assumptions["CAPEX"]
    })

    # EBIT
    model["EBIT"] = (
            model["Revenue"] * model["EBIT_Margin"]
    ).round(2)

    # NOPAT
    model["NOPAT"] = (
            model["EBIT"] * (1 - tax_rate)
    ).round(2)

    # Operating Working Capital
    model["Working_Capital"] = (
            model["Revenue"] * assumptions["WC_Ratio"]
    ).round(2)

    # Change in Working Capital
    model["Change_WC"] = (
        model["Working_Capital"].diff()
    ).round(2)

    # Known historical FY2026 change in working capital
    model.loc[
        model["Year"] == 2026,
        "Change_WC"
    ] = 3.19

    # FCFF
    model["FCFF"] = (
            model["NOPAT"]
            + model["D&A"]
            - model["CAPEX"]
            - model["Change_WC"]
    ).round(2)

    # Forecast-year number
    model["Forecast_Year"] = (
            model["Year"] - 2026
    )

    # Present value of FCFF
    model["PV_FCFF"] = (
            model["FCFF"]
            / (
                (1 + assumptions["WACC"])
                ** model["Forecast_Year"]
            )
    ).round(2)

    # FY2029 FCFF
    fcff_2029 = model.loc[
        model["Year"] == 2029,
        "FCFF"
    ].iloc[0]

    # Terminal Value
    terminal_value = (
            fcff_2029
            * (1 + assumptions["Terminal_Growth"])
            / (
                assumptions["WACC"]
                - assumptions["Terminal_Growth"]
            )
    )

    # Present value of Terminal Value
    pv_terminal_value = (
            terminal_value
            / ((1 + assumptions["WACC"]) ** 3)
    )

    # Present value of FY2027-FY2029 FCFF
    pv_forecast_fcff = model.loc[
        model["Year"] > 2026,
        "PV_FCFF"
    ].sum()

    # Enterprise Value
    enterprise_value = (
            pv_forecast_fcff
            + pv_terminal_value
    )

    # Equity Value
    equity_value = (
            enterprise_value
            + net_cash
    )

    # Fair Value per Share
    fair_value = (
            equity_value
            / shares_outstanding
    )

    # Upside or Downside
    upside_downside = (
                              (fair_value / market_price) - 1
                      ) * 100

    # Save summary result
    scenario_results.append({
        "Scenario": scenario_name,
        "WACC_Percent": round(
            assumptions["WACC"] * 100,
            2
        ),
        "Terminal_Growth_Percent": round(
            assumptions["Terminal_Growth"] * 100,
            2
        ),
        "WC_Ratio_Percent": round(
            assumptions["WC_Ratio"] * 100,
            2
        ),
        "FY2027_FCFF": model.loc[
            model["Year"] == 2027,
            "FCFF"
        ].iloc[0],
        "FY2029_FCFF": fcff_2029,
        "Enterprise_Value": round(
            enterprise_value,
            2
        ),
        "Equity_Value": round(
            equity_value,
            2
        ),
        "Fair_Value_Per_Share": round(
            fair_value,
            2
        ),
        "Upside_Downside_Percent": round(
            upside_downside,
            2
        )
    })

    # Save detailed yearly table
    model["Scenario"] = scenario_name

    scenario_details.append(model)

# =========================================================
# 4. CREATE FINAL TABLES
# =========================================================

scenario_summary = pd.DataFrame(
    scenario_results
)

scenario_detail_table = pd.concat(
    scenario_details,
    ignore_index=True
)

# =========================================================
# 5. DISPLAY SCENARIO SUMMARY
# =========================================================

print("\nCPE DCF SCENARIO MODEL V2")
print("=" * 110)

print(
    scenario_summary.to_string(
        index=False
    )
)

# =========================================================
# 6. DISPLAY DETAILED OPERATING FORECASTS
# =========================================================

print("\nCPE SCENARIO OPERATING FORECASTS")
print("=" * 130)

print(
    scenario_summary.to_string(
        index=False
    )
)
print(
    scenario_detail_table[
        [
            "Scenario",
            "Year",
            "Revenue",
            "EBIT_Margin",
            "EBIT",
            "NOPAT",
            "D&A",
            "CAPEX",
            "Working_Capital",
            "Change_WC",
            "FCFF",
            "PV_FCFF"
        ]
    ].to_string(index=False)
)

scenario_summary.to_csv(
    "CPE_DCF_Scenario_Summary.csv",
    index=False
)

scenario_detail_table.to_csv(
    "CPE_DCF_Scenario_Detail.csv",
    index=False
)

print("\nScenario Analysis exported successfully.")
