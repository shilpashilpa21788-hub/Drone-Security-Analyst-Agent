
import streamlit as st
import sqlite3
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Drone Security Analyst Agent",
    page_icon="🚁",
    layout="wide"
)

st.title("🚁 Drone Security Analyst Agent")
st.write("AI-powered drone monitoring and security analysis dashboard")

st.info(
    "This dashboard displays detection records and video-frame "
    "information from the drone monitoring prototype."
)

DB_PATH = Path(__file__).parent / "drone_events.db"


def load_table(table_name):
    if not DB_PATH.exists():
        return pd.DataFrame()

    try:
        with sqlite3.connect(DB_PATH) as conn:
            return pd.read_sql_query(
                f"SELECT * FROM {table_name} ORDER BY id DESC",
                conn
            )
    except Exception:
        return pd.DataFrame()


detections = load_table("detections")
frames = load_table("video_frames")

tab1, tab2, tab3 = st.tabs([
    "Dashboard",
    "Detection Records",
    "Video Frame Records"
])

with tab1:
    st.subheader("Monitoring Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Detections", len(detections))
    col2.metric("Video Frames", len(frames))

    if not detections.empty and "object_name" in detections.columns:
        people = detections[
            detections["object_name"].astype(str).str.lower() == "person"
        ]
        col3.metric("Person Detections", len(people))
    else:
        col3.metric("Person Detections", 0)

    st.subheader("Recent Detection Activity")

    if not detections.empty:
        st.dataframe(detections.head(10), use_container_width=True)
    else:
        st.warning(
            "No detection database found. Run the local drone monitoring "
            "project to generate detection records."
        )

with tab2:
    st.subheader("Search Detection Records")

    if not detections.empty:
        if "object_name" in detections.columns:
            search = st.text_input("Search by detected object")

            if search:
                detections = detections[
                    detections["object_name"].astype(str).str.contains(
                        search, case=False, na=False
                    )
                ]

        st.dataframe(detections, use_container_width=True)
    else:
        st.info("Detection records are not available.")

with tab3:
    st.subheader("Video Frame Information")

    if not frames.empty:
        st.dataframe(frames, use_container_width=True)
    else:
        st.info("Video frame records are not available.")

st.divider()
st.caption(
    "Drone Security Analyst Agent | Prototype developed using "
    "Python, YOLO, BLIP, SQLite and LangChain"
)
