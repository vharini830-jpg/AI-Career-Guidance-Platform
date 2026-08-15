import streamlit as st
import pandas as pd
from predictor import predict_career
from quiz_api import get_aptitude_questions

import requests
import html
import random


# =========================================================
# API QUESTIONS
# =========================================================

def get_api_questions(amount=5):

    url = "https://opentdb.com/api.php"

    params = {
        "amount": amount,
        "category": 18,
        "type": "multiple"
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:

        data = response.json()

        questions = []

        for q in data["results"]:

            question = html.unescape(q["question"])
            correct = html.unescape(q["correct_answer"])

            options = [
                html.unescape(answer)
                for answer in q["incorrect_answers"]
            ]

            options.append(correct)

            random.shuffle(options)

            questions.append({
                "question": question,
                "options": options,
                "correct": correct
            })

        return questions

    return []


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AI Career Guidance Platform",
    page_icon="🎯",
    layout="wide"
)


# =========================================================
# FIELD-SPECIFIC OPTIONS
# =========================================================

field_data = {

    "Computer Science & IT": {
        "interests": [
            "Coding",
            "Artificial Intelligence",
            "Data Science",
            "Cybersecurity",
            "Cloud Computing",
            "Web Development"
        ],
        "skills": [
            "Programming Skill",
            "Technical Knowledge",
            "Problem Solving Skill"
        ]
    },

    "Engineering": {
        "interests": [
            "Software Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Electrical Engineering",
            "Robotics",
            "Electronics"
        ],
        "skills": [
            "Technical Skill",
            "Engineering Knowledge",
            "Problem Solving Skill"
        ]
    },

    "Science": {
        "interests": [
            "Research",
            "Physics",
            "Chemistry",
            "Mathematics",
            "Scientific Analysis"
        ],
        "skills": [
            "Scientific Knowledge",
            "Analytical Skill",
            "Research Skill"
        ]
    },

    "Biology & Life Sciences": {
        "interests": [
            "Biotechnology",
            "Genetics",
            "Microbiology",
            "Environmental Science",
            "Research"
        ],
        "skills": [
            "Biological Knowledge",
            "Research Skill",
            "Analytical Skill"
        ]
    },

    "Healthcare": {
        "interests": [
            "Medicine",
            "Nursing",
            "Public Health",
            "Medical Research",
            "Healthcare Management"
        ],
        "skills": [
            "Medical Knowledge",
            "Communication Skill",
            "Patient Care Skill"
        ]
    },

    "Psychology": {
        "interests": [
            "Clinical Psychology",
            "Counseling Psychology",
            "Organizational Psychology",
            "Psychological Research",
            "Human Resources"
        ],
        "skills": [
            "Psychological Knowledge",
            "Communication Skill",
            "Empathy & Observation Skill"
        ]
    },

    "Commerce & Finance": {
        "interests": [
            "Accounting",
            "Finance",
            "Banking",
            "Investment",
            "Financial Analysis"
        ],
        "skills": [
            "Financial Knowledge",
            "Analytical Skill",
            "Communication Skill"
        ]
    },

    "Business & Management": {
        "interests": [
            "Business Management",
            "Marketing",
            "Entrepreneurship",
            "Business Analysis",
            "Human Resources"
        ],
        "skills": [
            "Business Knowledge",
            "Leadership Skill",
            "Communication Skill"
        ]
    },

    "Arts & Design": {
        "interests": [
            "Graphic Design",
            "UI/UX Design",
            "Animation",
            "Photography",
            "Creative Arts"
        ],
        "skills": [
            "Creativity Skill",
            "Design Skill",
            "Communication Skill"
        ]
    },

    "Law": {
        "interests": [
            "Corporate Law",
            "Criminal Law",
            "Civil Law",
            "Legal Research",
            "Human Rights"
        ],
        "skills": [
            "Legal Knowledge",
            "Communication Skill",
            "Logical Reasoning Skill"
        ]
    },

    "Education": {
        "interests": [
            "Teaching",
            "Educational Research",
            "Academic Counseling",
            "Special Education",
            "Educational Technology"
        ],
        "skills": [
            "Subject Knowledge",
            "Communication Skill",
            "Teaching Skill"
        ]
    },

    "Humanities & Social Sciences": {
        "interests": [
            "Sociology",
            "Political Science",
            "Social Work",
            "History",
            "Public Administration"
        ],
        "skills": [
            "Subject Knowledge",
            "Communication Skill",
            "Critical Thinking Skill"
        ]
    }
}


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🎯 AI Career Guidance Platform")

st.sidebar.success("Version 1.0")

st.sidebar.markdown("---")

st.sidebar.write("### 🚀 Platform Features")

st.sidebar.write("✅ Career Prediction")
st.sidebar.write("✅ Multiple Academic Fields")
st.sidebar.write("✅ Field-Specific Career Interests")
st.sidebar.write("✅ Field-Specific Skill Assessment")
st.sidebar.write("✅ Career Readiness Score")
st.sidebar.write("✅ Skill Visualization")
st.sidebar.write("✅ Skill Gap Analysis")
st.sidebar.write("✅ Recommended Courses")
st.sidebar.write("✅ Career Tips")
st.sidebar.write("✅ Learning Roadmap")
st.sidebar.write("✅ Aptitude Practice")

st.sidebar.markdown("---")

st.sidebar.info(
    "This platform helps students explore suitable career paths "
    "based on their academic field, skills and interests."
)


# =========================================================
# TITLE
# =========================================================

st.title("🎓 AI Career Guidance Platform")

st.subheader(
    "Cognitive Career Predictor & Skill Gap Analyzer"
)

st.info("""
👋 **Welcome!**

Complete the assessment below and click **Predict My Career**.

The platform provides:

✅ Career Prediction

✅ Career Readiness Score

✅ Field-Specific Skill Assessment

✅ Skill Visualization

✅ Skill Gap Analysis

✅ Recommended Courses

✅ Career Tips

✅ 3-Month Learning Roadmap

✅ Aptitude Practice
""")


# =========================================================
# STUDENT ASSESSMENT
# =========================================================

st.header("📝 Student Assessment")

name = st.text_input(
    "👤 Full Name"
)

field = st.selectbox(
    "🎓 Select Your Academic Field",
    list(field_data.keys())
)

selected_field = field_data[field]

interest = st.selectbox(
    "🎯 Select Your Career Interest",
    selected_field["interests"]
)


# =========================================================
# FIELD-SPECIFIC SKILLS
# =========================================================

st.subheader("📊 Rate Your Skills")

col1, col2 = st.columns(2)

with col1:

    skill1 = st.slider(
        f"📌 {selected_field['skills'][0]}",
        1,
        10,
        5
    )

    skill2 = st.slider(
        f"📌 {selected_field['skills'][1]}",
        1,
        10,
        5
    )

with col2:

    skill3 = st.slider(
        f"📌 {selected_field['skills'][2]}",
        1,
        10,
        5
    )


# =========================================================
# PREDICT BUTTON
# =========================================================

predict = st.button(
    "🚀 Predict My Career",
    use_container_width=True
)


# =========================================================
# CAREER PREDICTION
# =========================================================

if predict:

    if name.strip() == "":

        st.warning(
            "⚠️ Please enter your name before starting the assessment."
        )

    else:

        career, courses = predict_career(
            skill1,
            skill2,
            skill3,
            interest
        )


        # =================================================
        # READINESS SCORE
        # =================================================

        score = round(
            (
                (
                    skill1
                    + skill2
                    + skill3
                ) / 30
            ) * 100
        )


        st.success(
            f"Welcome, **{name}**! 👋"
        )


        # =================================================
        # STUDENT PROFILE
        # =================================================

        st.header("👤 Student Profile")

        st.info(f"""
**Name:** {name}

**Academic Field:** {field}

**Career Interest:** {interest}

**Recommended Career:** {career}
""")


        # =================================================
        # CAREER RECOMMENDATION
        # =================================================

        st.header("🏆 Career Recommendation")

        st.success(
            f"🎯 **{career}**"
        )


        # =================================================
        # CAREER READINESS SCORE
        # =================================================

        st.header("📈 Career Readiness Score")

        st.progress(score)

        st.write(
            f"## 🎯 {score}% Ready"
        )


        if score >= 80:

            st.success(
                "🌟 Excellent! You are highly prepared for this career."
            )

        elif score >= 60:

            st.warning(
                "👍 Good! Continue improving your skills."
            )

        else:

            st.error(
                "📚 Keep learning and practicing to improve your career readiness."
            )


                # =================================================
        # 📊 SKILL VISUALIZATION
        # =================================================

        st.header("📊 Skill Visualization")

        st.subheader("Your Current Skill Levels")

        st.write(
            f"💻 **{selected_field['skills'][0]}** — {skill1}/10"
        )

        st.progress(
            skill1 / 10
        )

        st.write(
            f"🧠 **{selected_field['skills'][1]}** — {skill2}/10"
        )

        st.progress(
            skill2 / 10
        )

        st.write(
            f"🎯 **{selected_field['skills'][2]}** — {skill3}/10"
        )

        st.progress(
            skill3 / 10
        )

        # =================================================
        # SKILL SUMMARY
        # =================================================

        st.header("📋 Skill Summary")

        average_score = (
            skill1
            + skill2
            + skill3
        ) / 3

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "⭐ Overall Skill Score",
                f"{average_score:.1f}/10"
            )

        with col2:

            if average_score >= 8:

                level = "Excellent"

            elif average_score >= 6:

                level = "Good"

            elif average_score >= 4:

                level = "Average"

            else:

                level = "Needs Improvement"

            st.metric(
                "📈 Skill Level",
                level
            )

        st.markdown("---")

        st.write(
            "💡 Your skill scores help identify your strengths "
            "and areas that may need improvement for your selected career."
        )


        # =================================================
        # RECOMMENDED COURSES
        # =================================================

        st.header("📚 Recommended Courses")

        for course in courses:

            st.write(
                "✅",
                course
            )


        # =================================================
        # CAREER TIPS
        # =================================================

        st.header("💡 Career Tips")

        st.info(
            f"""
Based on your interest in **{interest}**, focus on developing
relevant knowledge, practical skills, communication and
problem-solving abilities.

Try to complete projects, gain practical experience and
build a strong portfolio in your chosen career area.
"""
        )


        # =================================================
        # 3-MONTH ROADMAP
        # =================================================

        st.header("🗓️ 3-Month Learning Roadmap")

        st.markdown("""
### 📅 Month 1 — Foundation

- Learn fundamental concepts in your selected field
- Improve your core skills
- Study basic concepts related to your career interest


### 📅 Month 2 — Skill Development

- Learn industry-relevant tools
- Complete mini projects
- Practice aptitude and problem-solving


### 📅 Month 3 — Career Preparation

- Build one complete project
- Prepare your resume
- Create a professional portfolio
- Practice interviews
- Explore internship opportunities
""")


        st.balloons()

        st.toast(
            "🎉 Career Analysis Completed Successfully!"
        )


# =========================================================
# RESET
# =========================================================

st.divider()

if st.button(
    "🔄 Reset Assessment"
):

    st.rerun()


# =========================================================
# ABOUT
# =========================================================

st.divider()

st.markdown("""
## 📖 About the Platform

The **AI Career Guidance Platform** is an educational web application designed to help students explore suitable career paths based on their academic field, skills and career interests.

### ⭐ Features

- 🎯 Career Prediction
- 🎓 Multiple Academic Fields
- 📊 Field-Specific Skill Assessment
- 📈 Career Readiness Score
- 📋 Skill Gap Analysis
- 📚 Recommended Courses
- 💡 Career Tips
- 🗓️ Learning Roadmap
- 🧠 Aptitude Practice

---

**Platform Version:** 1.0

**Application Type:** Educational Career Guidance System

© 2026 AI Career Guidance Platform
""")


# =========================================================
# SHARE
# =========================================================

st.subheader(
    "🌐 Share this Platform"
)

col1, col2 = st.columns(2)

with col1:

    st.link_button(
        "💼 Share on LinkedIn",
        "https://www.linkedin.com/"
    )

with col2:

    st.link_button(
        "📧 Share by Email",
        "mailto:?subject=AI Career Guidance Platform"
    )

st.success(
    "Thank you for using the AI Career Guidance Platform! 🎉"
)


# =========================================================
# 🧠 COMPUTER SCIENCE APTITUDE - NEXT STEP
# =========================================================

if field == "Computer Science & IT":

    st.divider()

    st.header("🧠 Next Step: Aptitude Assessment")

    st.info(
        """
        🎯 You selected **Computer Science & IT**.

        Test your technical knowledge with a short
        aptitude assessment using questions fetched
        from an external API.
        """
    )

    if "show_aptitude" not in st.session_state:
        st.session_state.show_aptitude = False

    if st.button(
        "➡️ Start Aptitude Assessment",
        use_container_width=True
    ):

        st.session_state.show_aptitude = True
        st.session_state.api_questions = get_api_questions(5)


# =========================================================
# 🧠 API APTITUDE ASSESSMENT
# =========================================================

if (
    field == "Computer Science & IT"
    and st.session_state.get("show_aptitude", False)
):

    st.divider()

    st.header("🧠 Computer Science Aptitude Assessment")

    st.write(
        "Answer the following questions to test your "
        "technical knowledge."
    )

    if st.session_state.get("api_questions"):

        answers = {}

        for i, q in enumerate(
            st.session_state.api_questions
        ):

            st.markdown(
                f"### Question {i + 1} "
                f"of {len(st.session_state.api_questions)}"
            )

            st.write(q["question"])

            answers[i] = st.radio(
                "Select your answer:",
                q["options"],
                key=f"cs_question_{i}"
            )


        if st.button(
            "📊 Submit Aptitude Assessment",
            use_container_width=True
        ):

            aptitude_score = 0

            for i, q in enumerate(
                st.session_state.api_questions
            ):

                if answers[i] == q["correct"]:
                    aptitude_score += 1


            total_questions = len(
                st.session_state.api_questions
            )

            percentage = (
                aptitude_score / total_questions
            ) * 100


            st.success(
                "🎉 Aptitude Assessment Completed!"
            )

            st.metric(
                "🧠 Your Aptitude Score",
                f"{aptitude_score}/{total_questions}"
            )

            st.progress(
                percentage / 100
            )

            st.write(
                f"### 🎯 Score: {percentage:.0f}%"
            )


            if percentage >= 80:

                st.success(
                    "🌟 Excellent! Your technical aptitude is strong."
                )

            elif percentage >= 60:

                st.warning(
                    "👍 Good! Keep practicing to improve your technical skills."
                )

            else:

                st.info(
                    "📚 Keep learning and practicing technical concepts."
                )
