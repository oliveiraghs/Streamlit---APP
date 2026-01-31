import streamlit as st
import pandas as pd

st.title("Billboard Top 5: Março de 1997 📼")

df = pd.read_csv("musicas.csv")
df.columns = df.columns.str.lower().str.strip()

st.dataframe(
    df,
    column_config={
        "musica": "Nome da Música",
        "link": st.column_config.LinkColumn("Spotify", display_text="Ouvir 🎧")
    },
    hide_index=True,
    use_container_width=True
)
    
    