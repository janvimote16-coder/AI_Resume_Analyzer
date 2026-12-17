import streamlit as st
from pypdf import PdfReader
import re
import pandas as pd

# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

st.title("🤖 AI Resume Analyzer")

st.write(
    "Analyze your resume, compare it with a job description, "
    "identify skill gaps and improve your ATS performance."
)

st.divider()

# ---------------------------------------------------------
# INPUT SECTION
# ---------------------------------------------------------

uploaded_file = st.file_uploader(
    "📄 Upload Your Resume",
    type=["pdf"]
)

job_description = st.text_area(
    "💼 Paste Job Description",
    height=200,
    placeholder="Paste the job description here..."
)

# ---------------------------------------------------------
# MAIN ANALYSIS
# ---------------------------------------------------------

if uploaded_file is not None:

    st.success("✅ Resume uploaded successfully!")

    # -----------------------------------------------------
    # READ PDF
    # -----------------------------------------------------

    reader = PdfReader(uploaded_file)

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    resume_lower = resume_text.lower()

    # -----------------------------------------------------
    # RESUME STATISTICS
    # -----------------------------------------------------

    word_count = len(resume_text.split())

    # -----------------------------------------------------
    # SKILLS DATABASE
    # -----------------------------------------------------

    skills = [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "SQL",
        "Pandas",
        "NumPy",
        "Matplotlib",
        "Scikit-learn",
        "TensorFlow",
        "Keras",
        "Java",
        "React",
        "Streamlit",
        "Git"
    ]

    # -----------------------------------------------------
    # DETECT RESUME SKILLS
    # -----------------------------------------------------

    resume_skills = []

    for skill in skills:

        if skill.lower() in resume_lower:
            resume_skills.append(skill)

    # -----------------------------------------------------
    # RESUME SECTIONS
    # -----------------------------------------------------

    sections = {

        "Contact Information": [
            "email",
            "phone",
            "contact"
        ],

        "Education": [
            "education",
            "degree",
            "bachelor",
            "university",
            "college"
        ],

        "Experience": [
            "experience",
            "work experience",
            "employment",
            "internship"
        ],

        "Skills": [
            "skills",
            "technical skills",
            "technologies"
        ],

        "Projects": [
            "projects",
            "project"
        ],

        "Certifications": [
            "certifications",
            "certificate",
            "certified"
        ],

        "Achievements": [
            "achievements",
            "awards",
            "accomplishments"
        ]
    }

    detected_sections = []

    for section, keywords in sections.items():

        found = False

        for keyword in keywords:

            if keyword.lower() in resume_lower:

                found = True
                break

        if found:
            detected_sections.append(section)

    # -----------------------------------------------------
    # COMPLETENESS SCORE
    # -----------------------------------------------------

    completeness_score = (
        len(detected_sections)
        / len(sections)
    ) * 100

    # -----------------------------------------------------
    # FORMATTING SCORE
    # -----------------------------------------------------

    formatting_score = 0

    # Email check

    email_pattern = r'[\w.-]+@[\w.-]+\.\w+'

    if re.search(email_pattern, resume_text):

        formatting_score += 20

    # Phone check

    phone_pattern = r'(\+91[\s-]?)?[6-9]\d{9}'

    if re.search(phone_pattern, resume_text):

        formatting_score += 20

    # LinkedIn

    if "linkedin.com" in resume_lower:

        formatting_score += 15

    # GitHub

    if "github.com" in resume_lower:

        formatting_score += 15

    # Year

    year_pattern = r'\b(19|20)\d{2}\b'

    if re.search(year_pattern, resume_text):

        formatting_score += 15

    # Section headings

    heading_keywords = [
        "education",
        "skills",
        "projects",
        "experience"
    ]

    heading_count = 0

    for heading in heading_keywords:

        if heading in resume_lower:

            heading_count += 1

    if heading_count >= 3:

        formatting_score += 15

    # -----------------------------------------------------
    # JOB DESCRIPTION ANALYSIS
    # -----------------------------------------------------

    job_skills = []
    matching_skills = []
    missing_skills = []

    match_score = 0
    keyword_score = 0
    ats_score = 0

    found_keywords = []
    missing_keywords = []

    if job_description:

        job_lower = job_description.lower()

        # Job skills

        for skill in skills:

            if skill.lower() in job_lower:

                job_skills.append(skill)

        # Matching skills

        for skill in resume_skills:

            if skill in job_skills:

                matching_skills.append(skill)

        # Missing skills

        for skill in job_skills:

            if skill not in resume_skills:

                missing_skills.append(skill)

        # Job match

        if job_skills:

            match_score = (
                len(matching_skills)
                / len(job_skills)
            ) * 100

        ats_score = match_score

        # -------------------------------------------------
        # KEYWORD ANALYSIS
        # -------------------------------------------------

        keyword_list = [

            "data",
            "analysis",
            "model",
            "models",
            "training",
            "evaluation",
            "deployment",
            "algorithm",
            "algorithms",
            "neural",
            "network",
            "database",
            "problem solving",
            "programming",
            "development",
            "projects",
            "real-world",
            "preprocessing",
            "prediction",
            "statistics"
        ]

        for keyword in keyword_list:

            if keyword.lower() in job_lower:

                if keyword.lower() in resume_lower:

                    found_keywords.append(keyword)

                else:

                    missing_keywords.append(keyword)

        total_keywords = (
            len(found_keywords)
            + len(missing_keywords)
        )

        if total_keywords > 0:

            keyword_score = (
                len(found_keywords)
                / total_keywords
            ) * 100

    # -----------------------------------------------------
    # SKILLS SCORE
    # -----------------------------------------------------

    skills_score = (
        len(resume_skills)
        / len(skills)
    ) * 100

    # -----------------------------------------------------
    # LENGTH SCORE
    # -----------------------------------------------------

    if word_count >= 300:

        length_score = 100

    elif word_count >= 150:

        length_score = 70

    else:

        length_score = 40

    # -----------------------------------------------------
    # OVERALL SCORE
    # -----------------------------------------------------

    overall_score = (

        (match_score * 0.30)
        + (skills_score * 0.20)
        + (keyword_score * 0.15)
        + (completeness_score * 0.15)
        + (formatting_score * 0.20)

    )

    # -----------------------------------------------------
    # PROFESSIONAL DASHBOARD
    # -----------------------------------------------------

    st.header("📊 Resume Analysis Dashboard")

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:

        st.metric(
            "🏆 Overall Score",
            f"{overall_score:.1f}%"
        )

    with col2:

        st.metric(
            "🎯 ATS Score",
            f"{ats_score:.1f}%"
        )

    with col3:

        st.metric(
            "💼 Job Match",
            f"{match_score:.1f}%"
        )

    with col4:

        st.metric(
            "🧠 Skills",
            len(resume_skills)
        )

    with col5:

        st.metric(
            "📄 Words",
            word_count
        )

    st.divider()

    # -----------------------------------------------------
    # PERFORMANCE CHART
    # -----------------------------------------------------

    st.subheader("📈 Performance Overview")

    chart_data = pd.DataFrame({

        "Category": [
            "Overall",
            "ATS",
            "Job Match",
            "Keywords",
            "Completeness",
            "Formatting"
        ],

        "Score": [
            overall_score,
            ats_score,
            match_score,
            keyword_score,
            completeness_score,
            formatting_score
        ]

    })

    st.bar_chart(
        chart_data.set_index("Category")
    )

    # -----------------------------------------------------
    # TECHNICAL SKILLS
    # -----------------------------------------------------

    st.subheader("🧠 Technical Skills Detected")

    if resume_skills:

        skill_columns = st.columns(4)

        for i, skill in enumerate(resume_skills):

            with skill_columns[i % 4]:

                st.success(
                    "✅ " + skill
                )

    else:

        st.warning(
            "No recognized technical skills found."
        )

    # -----------------------------------------------------
    # RESUME SECTION ANALYSIS
    # -----------------------------------------------------

    st.subheader("📋 Resume Section Analysis")

    section_columns = st.columns(2)

    for i, section in enumerate(sections):

        with section_columns[i % 2]:

            if section in detected_sections:

                st.success(
                    "✅ " + section + " — Found"
                )

            else:

                st.error(
                    "❌ " + section + " — Missing"
                )

    # -----------------------------------------------------
    # SKILL GAP ANALYSIS
    # -----------------------------------------------------

    if job_description:

        st.subheader("🎯 Skill Gap Analysis")

        col1, col2 = st.columns(2)

        with col1:

            st.write("### ✅ Matching Skills")

            if matching_skills:

                for skill in matching_skills:

                    st.write(
                        "✅",
                        skill
                    )

            else:

                st.warning(
                    "No matching technical skills found."
                )

        with col2:

            st.write("### ❌ Missing Skills")

            if missing_skills:

                for skill in missing_skills:

                    st.write(
                        "❌",
                        skill
                    )

            else:

                st.success(
                    "🎉 No required skills are missing!"
                )

    # -----------------------------------------------------
    # JOB ROLE RECOMMENDATION
    # -----------------------------------------------------

    st.subheader("💼 Recommended Job Roles")

    roles = {

        "AI / ML Engineer": [
            "Python",
            "Machine Learning",
            "Deep Learning"
        ],

        "Data Analyst": [
            "Python",
            "SQL",
            "Pandas",
            "NumPy"
        ],

        "Python Developer": [
            "Python",
            "Git"
        ],

        "Web Developer": [
            "React",
            "Java",
            "Git"
        ],

        "Data Science Intern": [
            "Python",
            "Pandas",
            "NumPy",
            "Machine Learning"
        ]

    }

    role_scores = {}

    for role, required_skills in roles.items():

        matched = 0

        for skill in required_skills:

            if skill in resume_skills:

                matched += 1

        role_scores[role] = (
            matched
            / len(required_skills)
        ) * 100

    sorted_roles = sorted(
        role_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    for role, score in sorted_roles[:3]:

        st.write(
            f"### {role} — {score:.0f}% Match"
        )

        st.progress(
            int(score)
        )

    # -----------------------------------------------------
    # IMPROVEMENT SUGGESTIONS
    # -----------------------------------------------------

    st.subheader(
        "💡 Resume Improvement Suggestions"
    )

    suggestions = []

    if missing_skills:

        suggestions.append(
            "Add relevant missing skills only if you genuinely "
            "have or learn them: "
            + ", ".join(missing_skills)
        )

    if missing_keywords:

        suggestions.append(
            "Consider naturally including relevant job keywords "
            "that accurately describe your experience."
        )

    if completeness_score < 85:

        suggestions.append(
            "Improve your resume structure by adding missing sections."
        )

    if formatting_score < 80:

        suggestions.append(
            "Improve contact information and professional links "
            "such as LinkedIn and GitHub."
        )

    if match_score < 70 and job_description:

        suggestions.append(
            "Customize your resume to highlight experience and "
            "projects relevant to the job."
        )

    if word_count < 150:

        suggestions.append(
            "Your resume is quite short. Add relevant projects, "
            "experience and achievements."
        )

    if not suggestions:

        suggestions.append(
            "Your resume has a strong structure. Continue "
            "tailoring it for each job."
        )

    for suggestion in suggestions:

        st.info(
            "💡 " + suggestion
        )

    # -----------------------------------------------------
    # FINAL VERDICT
    # -----------------------------------------------------

    st.subheader(
        "🏆 Final Resume Verdict"
    )

    if overall_score >= 80:

        st.success(
            f"🌟 Excellent Resume — {overall_score:.1f}%"
        )

    elif overall_score >= 60:

        st.warning(
            f"👍 Good Resume — {overall_score:.1f}%"
        )

    else:

        st.error(
            f"⚠️ Resume Needs Improvement — {overall_score:.1f}%"
        )

    # -----------------------------------------------------
    # DOWNLOAD REPORT
    # -----------------------------------------------------

    st.subheader(
        "📥 Download Analysis Report"
    )

    report = f"""
AI RESUME ANALYZER REPORT
=========================

RESUME STATISTICS
-----------------
Resume Words: {word_count}
Technical Skills Found: {len(resume_skills)}
Sections Found: {len(detected_sections)} / {len(sections)}

SCORES
------
Overall Score: {overall_score:.1f}%
ATS Score: {ats_score:.1f}%
Job Match Score: {match_score:.1f}%
Keyword Match Score: {keyword_score:.1f}%
Completeness Score: {completeness_score:.1f}%
Formatting Score: {formatting_score:.1f}%

DETECTED SKILLS
---------------
{", ".join(resume_skills) if resume_skills else "None"}

MATCHING SKILLS
---------------
{", ".join(matching_skills) if matching_skills else "None"}

MISSING SKILLS
--------------
{", ".join(missing_skills) if missing_skills else "None"}

DETECTED SECTIONS
-----------------
{", ".join(detected_sections) if detected_sections else "None"}

MISSING KEYWORDS
----------------
{", ".join(missing_keywords) if missing_keywords else "None"}

RECOMMENDED JOB ROLES
---------------------
"""

    for role, score in sorted_roles[:3]:

        report += (
            f"- {role}: {score:.0f}% Match\n"
        )

    report += """
IMPROVEMENT SUGGESTIONS
-----------------------
"""

    for suggestion in suggestions:

        report += (
            "- " + suggestion + "\n"
        )

    st.download_button(
        label="📥 Download Resume Analysis Report",
        data=report,
        file_name="resume_analysis_report.txt",
        mime="text/plain"
    )
