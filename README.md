# Student Performance Analytics Dashboard

An interactive Streamlit dashboard built from the UCI Student Performance dataset files:
- `student-mat.csv` — Mathematics
- `student-por.csv` — Portuguese

## Features
- Interactive filters for subject, school, gender, age and final grade
- KPI summary, grade distributions and subject comparisons
- Analysis of study time, absences, past failures and grade progression
- Random Forest regression demonstration for estimating final grade
- Filtered data preview and CSV export

## Run locally

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Keep both CSV files in the project root beside `app.py`.

## Deploy with Streamlit Community Cloud
1. Push this repository to GitHub.
2. Open https://share.streamlit.io/ and sign in with GitHub.
3. Select **Create app**, choose this repository and branch.
4. Set the main file path to `app.py`.
5. Deploy. Keep both CSV files committed in the repository root.

## About Vercel
Vercel does not natively host a persistent Streamlit server. For this Streamlit project, Streamlit Community Cloud is the simplest free deployment path. If deployment on Vercel is mandatory, rebuild the interface as a React/Next.js frontend and host a compatible API separately.

## Dataset notes
The two files contain 395 Mathematics and 649 Portuguese records, each with 33 original columns. The dashboard adds a `subject` column when combining them. A pass-rate threshold of G3 >= 10 is used as a dashboard convention, not as a claim about every institution's grading policy.

## Model note
The prediction tab uses a Random Forest regressor and includes G1 and G2 as input features. It is intended as a demonstration, not a validated student-risk or admissions model. The displayed holdout metrics are calculated at runtime.
