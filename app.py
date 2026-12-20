import os

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

st.set_page_config(page_title="Student Performance Analyzer", page_icon="🎓", layout="wide")

DATA_PATH = "student_performance.csv"
FEATURES = [
    "study_hours",
    "attendance",
    "sleep_hours",
    "previous_score",
    "assignments_done",
    "internet_hours",
    "extracurricular",
]
TARGET = "final_score"


def grade_label(score):
    if score >= 75:
        return "Excellent"
    if score >= 60:
        return "Good"
    if score >= 40:
        return "Average"
    return "At Risk"


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


@st.cache_resource
def train_model(df):
    X = df[FEATURES]
    y = df[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    metrics = {
        "MAE": mean_absolute_error(y_test, preds),
        "R2": r2_score(y_test, preds),
    }
    return model, metrics


def build_suggestions(study, attendance, sleep, assignments, internet):
    tips = []
    if study < 3:
        tips.append("Increase daily study time to at least 3 hours.")
    if attendance < 75:
        tips.append("Improve attendance; aim for 75% or more.")
    if sleep < 6:
        tips.append("Get at least 6 to 7 hours of sleep for better focus.")
    if assignments < 12:
        tips.append("Complete more assignments to strengthen understanding.")
    if internet > 5:
        tips.append("Reduce non-study internet use to free up study time.")
    return tips


# ---------- Startup checks ----------
if not os.path.exists(DATA_PATH):
    st.error("Dataset not found. Run `python generate_dataset.py` first.")
    st.stop()

df = load_data()
model, metrics = train_model(df)

st.title("🎓 Student Performance Analysis System")
st.caption("AI/ML-based prediction and analysis of student academic performance")

tab_predict, tab_analyze, tab_about = st.tabs(["🔮 Predict", "📊 Analyze Data", "ℹ️ About"])

# ---------- Predict tab ----------
with tab_predict:
    st.subheader("Enter student details")
    col1, col2 = st.columns(2)
    with col1:
        study_hours = st.slider("Study hours per day", 0.0, 10.0, 4.0, 0.5)
        attendance = st.slider("Attendance (%)", 40.0, 100.0, 80.0, 0.5)
        sleep_hours = st.slider("Sleep hours per day", 4.0, 9.0, 7.0, 0.5)
    with col2:
        previous_score = st.slider("Previous exam score (%)", 30.0, 100.0, 60.0, 0.5)
        assignments_done = st.slider("Assignments completed (out of 20)", 0, 20, 15)
        internet_hours = st.slider("Internet usage per day (hours)", 0.0, 8.0, 3.0, 0.5)
        extracurricular = st.checkbox("Takes part in extracurricular activities")

    if st.button("Predict Performance", type="primary"):
        input_df = pd.DataFrame(
            [[study_hours, attendance, sleep_hours, previous_score,
              assignments_done, internet_hours, int(extracurricular)]],
            columns=FEATURES,
        )
        predicted = float(np.clip(model.predict(input_df)[0], 0, 100))
        level = grade_label(predicted)

        m1, m2 = st.columns(2)
        m1.metric("Predicted final score", f"{predicted:.1f}%")
        m2.metric("Performance level", level)

        if level in ("At Risk", "Average"):
            st.warning("This student may need support. Suggestions:")
        else:
            st.success("Strong outlook. Keep it up!")

        for tip in build_suggestions(study_hours, attendance, sleep_hours,
                                     assignments_done, internet_hours):
            st.write(f"- {tip}")

# ---------- Analyze tab ----------
with tab_analyze:
    c1, c2, c3 = st.columns(3)
    c1.metric("Students in dataset", len(df))
    c2.metric("Average final score", f"{df[TARGET].mean():.1f}%")
    c3.metric("Model R² / MAE", f"{metrics['R2']:.2f} / {metrics['MAE']:.1f}")

    df_view = df.copy()
    df_view["grade"] = df_view[TARGET].apply(grade_label)

    st.plotly_chart(
        px.histogram(df_view, x=TARGET, nbins=20, title="Score distribution"),
        use_container_width=True,
    )
    st.plotly_chart(
        px.scatter(df_view, x="study_hours", y=TARGET, color="grade",
                   title="Study hours vs final score"),
        use_container_width=True,
    )

    importance = pd.Series(model.feature_importances_, index=FEATURES).sort_values()
    st.plotly_chart(
        px.bar(x=importance.values, y=importance.index, orientation="h",
               title="What matters most (feature importance)",
               labels={"x": "Importance", "y": "Feature"}),
        use_container_width=True,
    )

    st.subheader("Dataset preview")
    st.dataframe(df_view.head(50), use_container_width=True)

# ---------- About tab ----------
with tab_about:
    st.markdown(
        """
**Purpose:** Predict a student's final exam score and performance level from academic
and lifestyle factors, and give practical suggestions for improvement.

**How it works:**
1. A synthetic dataset of 500 students is generated (`generate_dataset.py`).
2. A Random Forest Regression model is trained on 80% of the data.
3. The model is evaluated on the remaining 20% using R² and MAE.
4. Users enter student details and get a predicted score and performance level.

**Tech stack:** Python, Pandas, NumPy, Scikit-learn, Plotly, Streamlit
"""
    )
