import streamlit as st
import pandas as pd

df_titanic = pd.read_csv("Titanic-Dataset.csv")
df_saude = pd.read_csv("Teen_Mental_Health_Dataset.csv")
df_pokemon = pd.read_csv("Pokemon_Complete_Gen1_to_Gen9.csv")

#--------------------Titanic----------------------

st.header("Titanic")

sexo = st.selectbox("Sexo", ["Todos", "male", "female"])
classe = st.selectbox("Classe", ["Todas", 1, 2, 3])
sobreviveu = st.selectbox("Sobreviveu?", ["Todos", "Sim", "Não"])

idade_min = int(df_titanic["Age"].min())
idade_max = int(df_titanic["Age"].max())
faixa_idade = st.slider("Idade", min_value=idade_min, max_value=idade_max, value=(idade_min, idade_max))

df_filtrado = df_titanic

if sexo != "Todos":
    df_filtrado = df_filtrado[df_filtrado["Sex"] == sexo]

if classe != "Todas":
    df_filtrado = df_filtrado[df_filtrado["Pclass"] == classe]

if sobreviveu == "Sim":
    df_filtrado = df_filtrado[df_filtrado["Survived"] == 1]
elif sobreviveu == "Não":
    df_filtrado = df_filtrado[df_filtrado["Survived"] == 0]

df_filtrado = df_filtrado[
    (df_filtrado["Age"] >= faixa_idade[0]) &
    (df_filtrado["Age"] <= faixa_idade[1])
]

colunas = ["Name", "Sex", "Age", "Pclass", "Survived", "Fare"]
st.dataframe(df_filtrado[colunas])
st.write(f"Total de registros: {len(df_filtrado)}")

#--------------------Pokemon----------------------

st.header("Pokémon")

tipos = ["Todos"] + sorted(df_pokemon["type1"].dropna().unique().tolist())
tipo = st.selectbox("Tipo", tipos)

hp_min = int(df_pokemon["hp"].min())
hp_max = int(df_pokemon["hp"].max())
faixa_hp = st.slider("HP", min_value=hp_min, max_value=hp_max, value=(hp_min, hp_max))

atk_min = int(df_pokemon["attack"].min())
atk_max = int(df_pokemon["attack"].max())
faixa_atk = st.slider("Ataque", min_value=atk_min, max_value=atk_max, value=(atk_min, atk_max))

df_filtrado_poke = df_pokemon

if tipo != "Todos":
    df_filtrado_poke = df_filtrado_poke[df_filtrado_poke["type1"] == tipo]

df_filtrado_poke = df_filtrado_poke[
    (df_filtrado_poke["hp"] >= faixa_hp[0]) &
    (df_filtrado_poke["hp"] <= faixa_hp[1])
]

df_filtrado_poke = df_filtrado_poke[
    (df_filtrado_poke["attack"] >= faixa_atk[0]) &
    (df_filtrado_poke["attack"] <= faixa_atk[1])
]

colunas_poke = ["name", "type1", "type2", "hp", "attack", "defense", "speed"]
st.dataframe(df_filtrado_poke[colunas_poke])
st.write(f"Total de registros: {len(df_filtrado_poke)}")

#--------------------Saúde mental adolescente----------------------

st.header("Saúde Mental Adolecente")

generos = ["Todos"] + sorted(df_saude["gender"].dropna().unique().tolist())
genero = st.selectbox("Gênero", generos)

niveis_estresse = ["Todos"] + sorted(df_saude["stress_level"].dropna().unique().tolist())
estresse = st.selectbox("Nível de Estresse", niveis_estresse)

idade_min = int(df_saude["age"].min())
idade_max = int(df_saude["age"].max())
faixa_idade = st.slider("Idade", min_value=idade_min, max_value=idade_max, value=(idade_min, idade_max))

df_filtrado_saude = df_saude

if genero != "Todos":
    df_filtrado_saude = df_filtrado_saude[df_filtrado_saude["gender"] == genero]

if estresse != "Todos":
    df_filtrado_saude = df_filtrado_saude[df_filtrado_saude["stress_level"] == estresse]

df_filtrado_saude = df_filtrado_saude[
    (df_filtrado_saude["age"] >= faixa_idade[0]) &
    (df_filtrado_saude["age"] <= faixa_idade[1])
]

colunas_saude = ["age", "gender", "daily_social_media_hours", "sleep_hours", "stress_level", "anxiety_level", "depression_label"]
st.dataframe(df_filtrado_saude[colunas_saude])
st.write(f"Total de registros: {len(df_filtrado_saude)}")