import streamlit as st
import joblib
import pandas as pd

# Load the trained model
model = joblib.load('social_media_model.pkl')

st.title("Social Media Addiction Prediction App")

# Input Fields
age = st.number_input("Age", min_value=10, max_value=100, step=1)

gender = st.selectbox("Gender", ["Male", "Female"])

academic_level = st.selectbox("Academic Level", [
    "High School",
    "Undergraduate",
    "Postgraduate"
])

country = st.selectbox("Country", [
    "Pakistan",
    "USA",
    "UK",
    "India",
    "Other"
])

daily_usage = st.number_input(
    "Average Daily Usage (hours)",
    min_value=0,
    max_value=24,
    step=1
)

most_used_platform = st.selectbox("Most Used Platform", [
    "Facebook",
    "Instagram",
    "Twitter",
    "TikTok",
    "Other"
])

affects_academic = st.selectbox(
    "Does social media affect your academic performance?",
    ["Yes", "No"]
)

sleep_hours = st.number_input(
    "Sleep Hours per Night",
    min_value=0,
    max_value=24,
    step=1
)

mental_health_score = st.number_input(
    "Mental Health Score (0-100)",
    min_value=0,
    max_value=100,
    step=1
)

relationship_status = st.selectbox("Relationship Status", [
    "Single",
    "In Relationship",
    "Married"
])

conflicts_over_social_media = st.selectbox(
    "Do conflicts arise over your social media use?",
    ["Yes", "No"]
)

#Prediction Section
if st.button("Predict"):
    # Map text inputs to numeric values
    mappings = {
        "gender": {"Male": 0, "Female": 1},
        "academic": {"High School": 0, "Undergraduate": 1, "Postgraduate": 2},
        "country": {"Pakistan": 0, "USA": 1, "UK": 2, "India": 3, "Other": 4},
        "platform": {"Facebook": 0, "Instagram": 1, "Twitter": 2, "TikTok": 3, "Other": 4},
        "yes_no": {"Yes": 1, "No": 0},
        "relationship": {"Single": 0, "In Relationship": 1, "Married": 2},
    }

    # Create a DataFrame for the model
    features = pd.DataFrame([{
        "Age": age,
        "Gender": mappings["gender"][gender],
        "Academic_Level": mappings["academic"][academic_level],
        "Country": mappings["country"][country],
        "Avg_Daily_Usage_Hours": daily_usage,
        "Most_Used_Platform": mappings["platform"][most_used_platform],
        "Affects_Academic_Performance": mappings["yes_no"][affects_academic],
        "Sleep_Hours_Per_Night": sleep_hours,
        "Mental_Health_Score": mental_health_score,
        "Relationship_Status": mappings["relationship"][relationship_status],
        "Conflicts_Over_Social_Media": mappings["yes_no"][conflicts_over_social_media],
    }])

    # Perform prediction
    prediction = model.predict(features)[0]

    # Show message
    if prediction == 1:
        st.error("⚠ You are likely addicted to social media.")
    else:
        st.success("You are not addicted to social media.")
