import streamlit as st
import pandas as pd
import plotly.express as px
st.markdown("""
<h1 style='text-align: center; margin-bottom: 0;'>Aryan Dilip Chavan</h1>
<h4 style='text-align: center; margin-top: 5px;'>Artificial Intelligence and Data Science Student</h4>

<div style='
    display: flex;
    justify-content: center;
    align-items: center;
    flex-wrap: nowrap;
    gap: 15px;
    font-size: 16px;
    margin-top: 10px;
    white-space: nowrap;
'>

<span>📧 <a href="mailto:aryanwono1@gmail.com">aryanwono1@gmail.com</a></span>
<span>|</span>

<span>📞 +91-8668775211</span>
<span>|</span>

<span>📍 Pune</span>
<span>|</span>

<span>🔗 <a href="https://github.com/A-ryan8" target="_blank">GitHub</a></span>
<span>|</span>

<span>💻 <a href="https://leetcode.com/u/chavaaryan/" target="_blank">LeetCode</a></span>
<span>|</span>

<span>🔗 <a href="https://www.linkedin.com/in/aryan-chavan-b8aa75286/" target="_blank">LinkedIn</a></span>

</div>
""", unsafe_allow_html=True)
# ===== SELECTION BAR =====
st.divider()

# ===== SELECTION BAR =====
st.divider()

section = st.radio(
    "📌 Select Section",
    [
        "About",
        "Skills",
        "Projects",
        "Achievements",
        "Education",
        "Certifications",
        "Interests & Activities"
    ],
    horizontal=True
)
# ===== SKILLS SECTION =====
if section == "Skills":
    st.header("📊 Skills")

    skills = {
        "Python": 60,
        "C++": 80,
        "SQL": 50,
        "Machine Learning": 60,
        
        "Pandas":70,
        "NumPy": 70,
        
         "Matplotlib": 60,
         "Git & GitHub": 70,
         "DSA": 80,
    }

    import pandas as pd
    import plotly.express as px

    df = pd.DataFrame(list(skills.items()), columns=["Skill", "Level"])

    fig = px.bar(df, x="Skill", y="Level", title="Skills Overview")
    st.plotly_chart(fig, use_container_width=True)

# ===== ACHIEVEMENTS SECTION =====
if section == "Achievements":
    st.header("🏆 Achievements")

    import pandas as pd
    import plotly.express as px

    # ===== DATA =====
    scores = {
        "TCS NQT": 92,
        "Amazon ML": 57
    }

    ratings = {
        "Python": 5,
        "C++": 2
    }

    # ---- LeetCode Data ----
    easy = 124
    medium = 101
    hard = 21

    problems_solved = easy + medium + hard
    target_problems = 500

    max_streak = 90
    active_days = 202

    rank_position = 3000
    total_participants = 50000
    top_percent = round((rank_position / total_participants) * 100, 2)

    # ===== 1. SCORE VISUALIZATION =====
    st.subheader("📊 Performance Scores")

    df_scores = pd.DataFrame(list(scores.items()), columns=["Exam", "Score"])
    fig1 = px.bar(df_scores, x="Exam", y="Score", title="Score Comparison")
    st.plotly_chart(fig1, use_container_width=True)

    # ===== 2. CODING PRACTICE DASHBOARD =====
    st.subheader("💻 Coding Practice Dashboard")

    # ---- PIE CHART (Difficulty Distribution) ----
    df_problems = pd.DataFrame({
        "Difficulty": ["Easy", "Medium", "Hard"],
        "Count": [easy, medium, hard]
    })

    fig_pie = px.pie(
    df_problems,
    names="Difficulty",
    values="Count",
    title="Problem Difficulty Distribution",
    color="Difficulty",
    color_discrete_map={
        "Easy": "blue",
        "Medium": "gold",
        "Hard": "red"
    }
)
    st.plotly_chart(fig_pie, use_container_width=True)

    # ---- TOTAL PROBLEMS ----
    st.metric("Total Problems Solved", f"{problems_solved}")

    # ---- PROGRESS TOWARD TARGET ----
    st.write("🎯 Progress Toward Goal")
    st.progress(problems_solved / target_problems)
    st.write(f"{problems_solved} / {target_problems} Problems")

    # ---- STREAK ----
    st.write("🔥 Max Streak")
    st.progress(max_streak / 100)
    st.write(f"{max_streak} Days")

    # ---- ACTIVE DAYS ----
    st.write("📅 Active Days")
    st.progress(active_days / 365)
    st.write(f"{active_days} Days Active")

    # ---- BADGES ----
    st.subheader("🏅 Badges")
    st.success("🏅 50 Days Badge   |   🏅 100 Days Badge")

    # ===== 3. RATINGS (BAR CHART) =====
    st.subheader("⭐ Coding Ratings")

    df_ratings = pd.DataFrame(list(ratings.items()), columns=["Platform", "Stars"])
    fig2 = px.bar(df_ratings, x="Platform", y="Stars", title="HackerRank Ratings")
    st.plotly_chart(fig2, use_container_width=True)

    # ===== 4. RANK VISUALIZATION =====
    st.subheader("🏅 Ranking Performance")

    st.success(f"Top {top_percent}% in Amazon ML Challenge")

    
# ===== EDUCATION SECTION =====
if section == "Education":
    st.header("🎓 Education")

    import pandas as pd
    import plotly.express as px

    # ===== TIMELINE =====
    st.subheader("📍 Academic Journey")
    st.info("10th ➝ 12th ➝ Bachelor of Engineering (AI & DS)")

    st.markdown("---")

    # ===== 10th vs 12th COMPARISON =====
    st.subheader("📊 10th vs 12th Performance")

    data = pd.DataFrame({
        "Level": ["10th", "12th"],
        "Percentage": [84, 70]
    })

    fig = px.bar(
        data,
        x="Level",
        y="Percentage",
        color="Level",
        title="Academic Performance Comparison",
        text="Percentage"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ===== ENGINEERING =====
    with st.expander("🎓 B.E AI & Data Science"):

        st.write("🏫 JSPM's Jayawantrao Sawant College of Engineering, Pune")
        st.write("📊 Current CGPA: 8.5 / 10")

        st.markdown("---")

        # ===== SEMESTER DATA =====
        semesters = ["Sem 1", "Sem 2", "Sem 3", "Sem 4", "Sem 5"]
        sgpa = [9.1, 8.2, 8.4, 8.4, 8.3]

        df = pd.DataFrame({
            "Semester": semesters,
            "SGPA": sgpa
        })

        st.subheader("📈 Semester-wise Performance")

        fig2 = px.line(df, x="Semester", y="SGPA", markers=True,
                       title="SGPA Growth Over Semesters")

        st.plotly_chart(fig2, use_container_width=True)
        # ===== PROJECTS SECTION =====
if section == "Projects":
    st.header("🚀 Projects")

    import plotly.express as px
    import pandas as pd

    # ===== PROJECT 1 =====
    with st.expander("🎯 College Predictor Web Application"):

        st.subheader("❗ Problem")
        st.write("Students face difficulty selecting colleges based on MHT-CET scores, category, and region.")

        st.subheader("💡 Solution")
        st.write("Built a data-driven web application using Machine Learning and Streamlit to predict suitable colleges in real-time.")

        st.subheader("⚙️ Tech Stack")
        st.write("Python, Pandas, Scikit-learn, Streamlit")

        st.subheader("📊 Impact")
        col1, col2 = st.columns(2)
        col1.metric("Dataset Size", "1000+ Records")
        col2.metric("Prediction Speed", "Real-time")

        st.link_button("🔗 View Project", "https://mhtcet-predictor-2025.streamlit.app/")

    # ===== PROJECT 2 =====
    with st.expander("💰 Smart Product Pricing Model"):

        st.subheader("❗ Problem")
        st.write("Predicting product prices from unstructured text and images is complex and requires advanced ML techniques.")

        st.subheader("💡 Solution")
        st.write("Developed an ML model using NLP and image feature extraction to predict product prices accurately.")

        st.subheader("⚙️ Tech Stack")
        st.write("Python, NLP, Scikit-learn, Pandas")

        st.subheader("📊 Impact")
        col1, col2 = st.columns(2)
        col1.metric("Dataset Size", "75,000+ Products")
        col2.metric("Evaluation Metric", "MAE Optimization")

        # OPTIONAL: Model Comparison Chart
        st.subheader("📈 Model Comparison")

        models = ["Linear Regression", "Random Forest"]
        scores = [65, 80]   # replace with your actual performance

        df = pd.DataFrame({
            "Model": models,
            "Performance": scores
        })

        fig = px.bar(df, x="Model", y="Performance", title="Model Performance Comparison")
        st.plotly_chart(fig, use_container_width=True)

        st.link_button("🔗 View Project", "https://github.com/YOUR_REPO_LINK")