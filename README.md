# 🎓 Student Performance Analysis System

An AI/ML web application that predicts a student's final exam score and performance
level from academic and lifestyle factors, and gives improvement suggestions.

**Topic:** ML – Student Performance Prediction System
**Technologies:** Python, Pandas, NumPy, Scikit-learn, Plotly, Streamlit

## Project Structure

```
student-performance-analyzer/
├── app.py                    # Streamlit web application
├── generate_dataset.py       # Creates the student dataset
├── student_performance.csv   # Dataset (generated)
├── requirements.txt          # Python libraries
└── README.md
```

## Run Locally

```bash
# 1. Install libraries
pip install -r requirements.txt

# 2. Generate the dataset (only once)
python generate_dataset.py

# 3. Start the web app
streamlit run app.py
```

Open the link shown in the terminal (usually http://localhost:8501).

## Features

- **Predict:** Enter study hours, attendance, sleep, previous score, and more to get a predicted score and performance level.
- **Analyze Data:** Score distribution, study-hours vs score chart, feature importance, and dataset preview.
- **About:** Explains the approach and technology used.

## Deploy on GitHub and Streamlit Community Cloud

**Step 1: Upload to GitHub**

```bash
git init
git add .
git commit -m "Initial commit: Student Performance Analysis System"
git branch -M main
git remote add origin https://github.com/<your-username>/student-performance-analyzer.git
git push -u origin main
```

Create the empty repository on github.com first (keep it **Public**).

**Step 2: Deploy the app**

1. Go to https://share.streamlit.io and sign in with GitHub.
2. Click **Create app** → **Deploy from existing repo**.
3. Select your repository, branch `main`, and main file path `app.py`.
4. Click **Deploy**. You get a public URL to share.

Note: Streamlit Cloud does not run `generate_dataset.py` for you, so the
`student_performance.csv` file must be committed to GitHub (it is included in this repo).

## Future Improvements

- Upload a CSV for batch predictions
- Use a real dataset (for example, from Kaggle)
- Add a classification model for Pass/Fail
- Save student records to a database
