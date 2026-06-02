import requests
import pandas as pd

SCHEME_CODE = 125497
URL = f"https://api.mfapi.in/mf/{SCHEME_CODE}"

response = requests.get(URL)

if response.status_code == 200:
    data = response.json()

    
    nav_df = pd.DataFrame(data["data"])

    
    nav_df["scheme_code"] = SCHEME_CODE
    nav_df["scheme_name"] = data.get("meta", {}).get("scheme_name")

    
    output_path = "data/raw/HDFC_Top100_NAV.csv"
    nav_df.to_csv(output_path, index=False)

    print("Saved:", output_path)
    print(nav_df.head())

else:
    print("API Error:", response.status_code)