import streamlit as st
import plotly.express as px
import pandas as pd
from api_client import ingest_document, search_coincidences, get_clusters, get_anomalies


def show_ingest():
    st.header("Ingest Document 📄")
    uploaded = st.file_uploader("Upload your file (PDF or TXT)", type=["pdf", "txt"])
    if uploaded:
        try:
            doc_id = ingest_document(uploaded.getvalue(), uploaded.name)
            st.success
        except Exception as e:
            st.error("Error ingesting document: {e}")


def show_search():
    st.header("Search Coincidences 🔍")
    n_results = st.slider("Max number of results: ", 1, 100)

    query = st.text_input("Consult text")

    if st.button("Search"):
        try:
            data = search_coincidences(query, n_results)
            df = pd.DataFrame(data)

            st.dataframe(df, use_container_width=True)

        except Exception as e:
            st.error(f"Search error: {e}")


def show_visualization():

    st.header("Visualize Clusters and anomalies 📈")
    k_min = st.slider("k_min", 2, 10, value=2)
    k_max = st.slider("k_max", k_min, 20, value=5)

    if st.button("Search anomalies"):

        try:

            # Obtaining TSNE & KMEANs

            clusters = get_clusters(
                perplexity=30.0, tsne_components=2, k_min=k_min, k_max=k_max
            )
            anomalies = get_anomalies()
            anomalies_map = {d["id"]: d["anomaly"] for d in anomalies}
            scores_map = {d["id"]: d["score"] for d in anomalies}
            df = pd.DataFrame(
                {
                    "id": clusters["ids"],
                    "x": [p[0] for p in clusters["tsne"]],
                    "y": [p[1] for p in clusters["tsne"]],
                    "cluster": clusters["labels"],
                    "source": clusters["sources"],
                    "anomaly": [anomalies_map.get(i, False) for i in clusters["ids"]],
                    "score": [scores_map.get(i, 0.0) for i in clusters["ids"]],
                }
            )

            fig = px.scatter(
                df,
                x="x",
                y="y",
                color="cluster",
                symbol="anomaly",
                hover_name="source",
                hover_data=["score"],
                width=800,
                height=600,
                title="t-SNE + KMeans Clusters with anomalies",
            )

            fig.update_layout(
                legend=dict(
                    orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1
                ),
                margin=dict(l=20, r=20, t=50, b=20),
            )

            st.plotly_chart(fig, use_container_width=True)

        except Exception as e:
            st.error(f"Visualization error: {e}")
