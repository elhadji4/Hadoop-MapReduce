from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Lire le CSV exporté (revenue.csv se trouve à la racine du dépôt, un niveau au-dessus de ce script)
CHEMIN_CSV = Path(__file__).resolve().parent.parent / "revenue.csv"
df = pd.read_csv(CHEMIN_CSV, sep="\t", header=None)
df.columns = ["Product", "Revenue"]

# Afficher le tableau
print(df)

# Graphique du revenu par produit
plt.figure(figsize=(8,5))
sns.barplot(x="Product", y="Revenue", data=df, palette="viridis")
plt.title("Revenu total par produit")
plt.ylabel("Revenu (€)")
plt.xlabel("Produit")
plt.show()
