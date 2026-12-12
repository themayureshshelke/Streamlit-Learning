
import streamlit as st
import pandas as pd


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Workout Dashboard",
    page_icon="🏋️",
    layout="wide"
)

st.title("Workout Dashboard")
st.caption("Practice dashboard using Python, Pandas and Streamlit.")

st.divider()


# --------------------------------------------------
# 2. SAMPLE WORKOUT DATA
# --------------------------------------------------

workout_data = {
    "Date": [
        "2026-11-16",
        "2026-11-18",
        "2026-11-20",
        "2026-11-22",
        "2026-11-24",
        "2026-11-26"
    ],

    "Training Day": [
        "Legs",
        "Chest",
        "Back",
        "Shoulders",
        "Arms",
        "Compound Lifts"
    ],

    "Exercises": [5, 5, 6, 4, 5, 4],

    "Sets": [18, 16, 19, 14, 17, 12],

    "Duration (min)": [70, 65, 75, 55, 60, 80],

    "Volume (kg)": [8200, 5400, 6800, 3100, 2700, 7600]
}
