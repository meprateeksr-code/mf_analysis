import pandas as pd

fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/all_5_funds_nav.csv")

fund_master["amfi_code"] = fund_master["amfi_code"].astype(str)
nav_history["scheme_code"] = nav_history["scheme_code"].astype(str)

master_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["scheme_code"])

matched = master_codes & nav_codes
missing = master_codes - nav_codes


summary = f"""
AMFI VALIDATION REPORT
----------------------

Total AMFI codes in fund_master : {len(master_codes)}
Total codes in NAV history      : {len(nav_codes)}
Matched codes                   : {len(matched)}
Missing codes                   : {len(missing)}

Sample Missing Codes:
{list(missing)[:10]}
"""

print(summary)


with open("reports/amfi_validation_report.txt", "w") as f:
    f.write(summary)