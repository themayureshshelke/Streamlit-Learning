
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

# Convert the dictionary into a Pandas DataFrame.
df = pd.DataFrame(workout_data)

# Convert the Date column into actual dates.
df["Date"] = pd.to_datetime(df["Date"])


# --------------------------------------------------
# 3. CALCULATE DASHBOARD METRICS
# --------------------------------------------------

total_workouts = len(df)

total_sets = df["Sets"].sum()

total_volume = df["Volume (kg)"].sum()

average_duration = df["Duration (min)"].mean()


# --------------------------------------------------
# 4. DISPLAY METRICS
# --------------------------------------------------

st.header("Training Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Workouts",
    total_workouts
)

col2.metric(
    "Total Sets",
    total_sets
)

col3.metric(
    "Total Volume",
    f"{total_volume:,} kg"
)

col4.metric(
    "Average Duration",
    f"{average_duration:.0f} min"
)


st.divider()


# --------------------------------------------------
# 5. DISPLAY CHARTS
# --------------------------------------------------

st.header("Training Analytics")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:

    st.subheader("Training Volume")

    st.bar_chart(
        df,
        x="Training Day",
        y="Volume (kg)"
    )


with chart_col2:

    st.subheader("Bench Press Progression")

    strength_data = pd.DataFrame({
        "Date": pd.to_datetime([
            "2026-11-01",
            "2026-11-08",
            "2026-11-15",
            "2026-11-22",
            "2026-11-29"
        ]),

        "Bench Press (kg)": [
            60,
            62.5,
            65,
            65,
            67.5
        ]
    })

    st.line_chart(
        strength_data,
        x="Date",
        y="Bench Press (kg)"
    )


st.divider()


# --------------------------------------------------
# 6. WORKOUT HISTORY
# --------------------------------------------------

st.header("Workout History")

selected_day = st.selectbox(
    "Filter by Training Day",
    ["All"] + df["Training Day"].tolist()
)

if selected_day == "All":

    filtered_data = df

else:

    filtered_data = df[
        df["Training Day"] == selected_day
    ]


st.dataframe(
    filtered_data,
    hide_index=True,
    width="stretch"
)


st.caption("Practice data only. Nothing is saved to a database.")
