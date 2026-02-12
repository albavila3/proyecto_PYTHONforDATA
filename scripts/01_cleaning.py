import pandas as pd

bank = pd.read_csv("../data/raw/bank-additional.csv")
customers = pd.read_excel("../data/raw/customer-details.xlsx", sheet_name=None)

customers_df = pd.concat(customers.values(), ignore_index=True)

bank["date"] = pd.to_datetime(bank["date"], errors="coerce")
customers_df["Dt_Customer"] = pd.to_datetime(customers_df["Dt_Customer"], errors="coerce")

bank = bank.drop_duplicates()
customers_df = customers_df.drop_duplicates()

bank.to_csv("../data/processed/bank_clean.csv", index=False)
customers_df.to_csv("../data/processed/customer_clean.csv", index=False)

print("Cleaning done")
