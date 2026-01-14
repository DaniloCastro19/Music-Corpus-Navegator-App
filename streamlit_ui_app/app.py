import streamlit as st

from ui_sections import show_ingest, show_search, show_visualization

st.title("Music Library Explorer")
st.subheader(
    "“All the specific musical knowledge you need, in one place, just a click away.”"
)

page = st.sidebar.radio(
    "Go to",
    [
        "Ingest Document 📄",
        "Search Coincidences 🔍",
        "Visualize clusters & anomalies 📈",
    ],
)

if page == "Ingest Document 📄":
    show_ingest()
elif page == "Search Coincidences 🔍":
    show_search()
else:
    show_visualization()
