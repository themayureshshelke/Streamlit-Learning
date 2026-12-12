
import streamlit as st

# Configure the page
st.set_page_config(
    page_title="Streamlit Basics",
    page_icon="🏋️",
    layout="centered"
)

# Page heading
st.title("My First Streamlit Application")

st.write(
    "This is my first practice application using Python and Streamlit."
)

st.divider()

# User input section
st.header("Workout Entry Practice")

# Group related inputs into a form
with st.form("workout_form"):

    name = st.text_input("Your Name")

    training_day = st.selectbox(
        "Training Day",
        ["Legs", "Chest", "Back", "Shoulders", "Arms", "Compound Lifts"]
    )

    exercise = st.selectbox(
        "Select Exercise",
        [
            "Barbell Bench Press",
            "Barbell Back Squat",
            "Deadlift",
            "Pull-ups",
            "Dumbbell Shoulder Press"
        ]
    )

    #Workout Experience
    workout_Experience = st.selectbox("" \
        "Select Experience",
                                           ["Beginner",
                                            "Intermediate",
                                            "Advanced"]
                                           )

    #Rest Time
    Rest_Time = st.number_input("Seconds",
                              min_value=0,
                              max_value=600,
                              value=90,
                              step=15
                              )

    # Display two inputs side by side
    col1, col2 = st.columns(2)

    with col1:
        weight = st.number_input(
            "Weight (kg)",
            min_value=0.0,
            max_value=400.0,
            value=20.0,
            step=2.5
        )

    with col2:
        reps = st.number_input(
            "Repetitions",
            min_value=1,
            max_value=100,
            value=10,
            step=1
        )

    # Submit the form
    submitted = st.form_submit_button("Preview Workout")

# Process the submitted information
if submitted:

    if not name.strip():
        st.warning("Please enter your name.")

    else:
        st.success("Workout preview created!")

        st.subheader("Your Entry")

        st.write(f"Name: {name}")
        st.write(f"Training Day: {training_day}")
        st.write(f"Exercise: {exercise}")

        # Display workout numbers
        col1, col2 = st.columns(2)

        col1.metric("Weight", f"{weight:g} kg")
        col2.metric("Repetitions", reps)
        st.write(f"Workout Expereince", workout_Experience)
        st.write(f"Rest Time took",Rest_Time)

        st.info(
            "This is only a practice preview. "
            "No information has been saved to a database."
        )

    