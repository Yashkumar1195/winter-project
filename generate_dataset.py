"""
Generates a synthetic student performance dataset (student_performance.csv).
Run once:  python generate_dataset.py
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 500

study_hours = rng.uniform(0, 10, n).round(1)          # hours/day
attendance = rng.uniform(40, 100, n).round(1)         # percent
sleep_hours = rng.uniform(4, 9, n).round(1)           # hours/day
previous_score = rng.uniform(30, 100, n).round(1)     # percent
assignments_done = rng.integers(0, 21, n)             # out of 20
internet_hours = rng.uniform(0, 8, n).round(1)        # hours/day
extracurricular = rng.integers(0, 2, n)               # 0 = no, 1 = yes
noise = rng.normal(0, 4, n)

final_score = (
    5
    + 2.5 * study_hours
    + 0.25 * attendance
    + 0.35 * previous_score
    + 0.8 * assignments_done
    + 0.5 * sleep_hours
    - 1.2 * internet_hours
    + 2.0 * extracurricular
    + noise
)
final_score = np.clip(final_score, 0, 100).round(1)

df = pd.DataFrame({
    "study_hours": study_hours,
    "attendance": attendance,
    "sleep_hours": sleep_hours,
    "previous_score": previous_score,
    "assignments_done": assignments_done,
    "internet_hours": internet_hours,
    "extracurricular": extracurricular,
    "final_score": final_score,
})

df.to_csv("student_performance.csv", index=False)
print(f"Saved student_performance.csv with {len(df)} rows.")
