import requests
import pandas as pd

funds = {
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_LargeCap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

all_data = []

for name, code in funds.items():
    url = f"https://api.mfapi.in/mf/{code}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        df = pd.DataFrame(data["data"])

        df["scheme_code"] = code
        df["scheme_name"] = data.get("meta", {}).get("scheme_name")
        df["fund_label"] = name

        df.to_csv(f"data/raw/{name}_NAV.csv", index=False)

        all_data.append(df)

        print(f"Downloaded: {name}")

    else:
        print(f"Failed: {name}")


combined = pd.concat(all_data)
combined.to_csv("data/raw/all_5_funds_nav.csv", index=False)