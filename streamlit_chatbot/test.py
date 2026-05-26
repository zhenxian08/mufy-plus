import streamlit as st
import pandas as pd
import time
from datetime import datetime

# Page configuration
st.set_page_config(page_title="Study Tracker & Planner", page_icon="📚", layout="wide")
st.title("📚 Student Productivity Dashboard")
st.write("Track your active study sessions and map out your perfect weekly schedule.")

# Initialize session state to save study logs and timetable data
if "study_logs" not in st.session_state:
    st.session_state.study_logs = pd.DataFrame(columns=["Subject", "Date", "Duration (Mins)"])

if "timetable" not in st.session_state:
    st.session_state.timetable = {}

# Layout: Two main columns for Tracker and Planner
col1, col2 = st.columns([1, 1], gap="large")

# ------------------------------------------------------------------
# COLUMN 1: SUBJECT & STUDY TIME TRACKER
# ------------------------------------------------------------------
with col1:
    st.header("⏱️ Active Study Tracker")
    
    # User Input for Subject
    subject = st.text_input("Enter Subject Name (e.g., Math, History):", placeholder="Physics...")
    duration_min = st.number_input("Study Session Target (Minutes):", min_value=1, max_value=180, value=25)
    
    # Timer control button
    if st.button("Start Study Session"):
        if subject.strip() == "":
            st.warning("Please enter a subject name first!")
        else:
            st.info(f"🚀 Session started for **{subject}**. Keep focusing!")
            
            # Simple progress countdown bar
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            total_seconds = duration_min * 60
            
            # Simulate timer (scaled down slightly for demo purposes if needed, 
            # but standard time.sleep(1) handles real-time ticking)
            for i in range(total_seconds):
                percent_complete = int((i + 1) / total_seconds * 100)
                progress_bar.progress(percent_complete)
                
                mins_left, secs_left = divmod(total_seconds - i, 60)
                status_text.text(f"Time Remaining: {mins_left:02d}:{secs_left:02d}")
                time.sleep(1)
                
            st.balloons()
            st.success(f"🎉 Completed {duration_min} minutes of {subject}!")
            
            # Save data to session log
            new_log = pd.DataFrame([{
                "Subject": subject,
                "Date": datetime.today().strftime('%Y-%m-%d'),
                "Duration (Mins)": duration_min
            }])
            st.session_state.study_logs = pd.concat([st.session_state.study_logs, new_log], ignore_index=True)

    st.subheader("📊 Study Session History")
    if not st.session_state.study_logs.empty:
        st.dataframe(st.session_state.study_logs, use_container_width=True)
        
        # Calculate total grand time
        total_time = st.session_state.study_logs["Duration (Mins)"].sum()
        st.metric(label="Total Study Time Accumulation", value=f"{total_time} Mins")
    else:
        st.info("No study sessions logged yet.")

# ------------------------------------------------------------------
# COLUMN 2: TIMETABLE PLANNER BASED ON USER REQUIREMENTS
# ------------------------------------------------------------------
with col2:
    st.header("📅 Weekly Timetable Planner")
    st.write("Input your requirements below to map slots directly onto your weekly grid.")
    
    # Input controls
    day_choice = st.selectbox("Select Day:", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    time_slot = st.selectbox("Select Time Slot:", ["08:00 - 10:00", "10:00 - 12:00", "12:00 - 14:00", "14:00 - 16:00", "16:00 - 18:00", "20:00 - 22:00"])
    planned_subject = st.text_input("Planned Subject/Activity:", placeholder="Group Project Study...")

    if st.button("Assign to Timetable"):
        if planned_subject.strip() == "":
            st.warning("Please specify an activity or subject.")
        else:
            # Save to timetable structure
            if day_choice not in st.session_state.timetable:
                st.session_state.timetable[day_choice] = {}
            st.session_state.timetable[day_choice][time_slot] = planned_subject
            st.success(f"Updated schedule for {day_choice}!")

    st.subheader("Your Weekly Matrix Schedule")
    
    # Constructing a clean grid display matrix
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    slots = ["08:00 - 10:00", "10:00 - 12:00", "12:00 - 14:00", "14:00 - 16:00", "16:00 - 18:00", "20:00 - 22:00"]
    
    # Initialize blank structural dictionary
    grid_data = {day: {slot: "-" for slot in slots} for day in days}
    
    # Populate dictionary with saved items from state
    for d in st.session_state.timetable:
        for s in st.session_state.timetable[d]:
            grid_data[d][s] = st.session_state.timetable[d][s]
            
    # Convert structured dict over to Pandas DataFrame Matrix
    schedule_df = pd.DataFrame(grid_data).T
    st.table(schedule_df)