import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

bank = pd.read_csv("../data/processed/bank_clean.csv")

print(bank.describe())
print("Edad media:", bank["age"].mean())
print(bank["y"].value_counts())

print(bank.groupby("y")["age"].mean())

plt.hist(bank["age"], bins=20)
plt.title("Distribución de edades")
plt.savefig("../data/processed/hist_age.png")
plt.close()

sns.countplot(x="y", data=bank)
plt.title("Suscripciones")
plt.savefig("../data/processed/subscriptions.png")
plt.close()

sns.heatmap(bank.corr(numeric_only=True))
plt.title("Correlaciones")
plt.savefig("../data/processed/corr.png")
plt.close()

print("EDA done")
