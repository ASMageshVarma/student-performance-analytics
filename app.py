
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Performance Analysis")
st.write("Analyze Mathematics and Portuguese student performance.")

# Load datasets
@st.cache_data
def load_data():
    math = pd.read_csv("student-mat.csv", sep=";")
    portuguese = pd.read_csv("student-por.csv", sep=";")

    math["Subject"] = "Mathematics"
    portuguese["Subject"] = "Portuguese"

    return pd.concat([math, portuguese], ignore_index=True)

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")

subject = st.sidebar.multiselect(
    "Select Subject",
    df["Subject"].unique(),
    default=df["Subject"].unique().tolist()
)

gender = st.sidebar.multiselect(
    "Select Gender",
    df["sex"].unique(),
    default=df["sex"].unique().tolist()
)

filtered = df[
    (df["Subject"].isin(subject)) &
    (df["sex"].isin(gender))
]

# Dashboard metrics
st.subheader("📊 Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", len(filtered))

col2.metric(
    "Average Final Grade",
    round(filtered["G3"].mean(), 2)
)

col3.metric(
    "Pass Percentage",
    f"{(filtered['G3'].ge(10).mean() * 100):.1f}%"
)

col4.metric(
    "Average Absences",
    round(filtered["absences"].mean(), 2)
)

st.divider()

# Grade distribution
st.subheader("📈 Final Grade Distribution")

fig1 = px.histogram(
    filtered,
    x="G3",
    color="Subject",
    title="Distribution of Final Grades",
    nbins=20
)

st.plotly_chart(fig1, use_container_width=True)

# Subject comparison
st.subheader("📚 Subject Comparison")

subject_avg = filtered.groupby("Subject")["G3"].mean().reset_index()

fig2 = px.bar(
    subject_avg,
    x="Subject",
    y="G3",
    color="Subject",
    text_auto=".2f",
    title="Average Grade by Subject"
)

st.plotly_chart(fig2, use_container_width=True)

# Study time analysis
st.subheader("📖 Study Time vs Final Grade")

fig3 = px.box(
    filtered,
    x="studytime",
    y="G3",
    title="Study Time and Student Performance",
    labels={
        "studytime": "Study Time Category",
        "G3": "Final Grade"
    }
)

st.plotly_chart(fig3, use_container_width=True)

# Absences analysis
st.subheader("📅 Absences vs Performance")

fig4 = px.scatter(
    filtered,
    x="absences",
    y="G3",
    color="Subject",
    title="Absences vs Final Grade"
)

st.plotly_chart(fig4, use_container_width=True)

# Student data
st.subheader("📋 Student Records")

st.dataframe(filtered, use_container_width=True)

# Download data
csv = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Student Data",
    data=csv,
    file_name="student_performance.csv",
    mime="text/csv"
)

st.success("Student Performance Dashboard Loaded Successfully!")
