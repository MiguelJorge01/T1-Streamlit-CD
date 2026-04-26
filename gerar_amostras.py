import pandas as pd

df_pokemon = pd.read_csv("Pokemon_Complete_Gen1_to_Gen9.csv")
df_pokemon = df_pokemon.sample(n=1000, random_state=42)
df_pokemon.to_csv("Pokemon_Complete_Gen1_to_Gen9.csv", index=False)
print("Pokemon amostrado: 1000 linhas")

df_saude = pd.read_csv("Teen_Mental_Health_Dataset.csv")
df_saude = df_saude.sample(n=1000, random_state=42)
df_saude.to_csv("Teen_Mental_Health_Dataset.csv", index=False)
print("Saúde Mental amostrado: 1000 linhas")