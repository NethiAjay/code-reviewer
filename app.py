import streamlit as st
from utils.analyzer import analyze_code, calculate_quality_score
from utils.checker import check_issues, check_good_practices
from utils.suggestions import generate_suggestions, generate_questions

# Page Configuration
st.set_page_config(page_title="Code Reviewer", layout="wide")

st.title("💻 Intelligent Code Reviewer")

st.sidebar.header("Instructions")
st.sidebar.write("Paste your Python code below to analyze quality and get suggestions.")

# Input Area
code = st.text_area("Paste your Python Code Here", height=300)

if st.button("Analyze Code"):
    if code.strip() == "":
        st.warning("Please paste some code first.")
    else:
        with st.spinner("Analyzing code..."):
            # Logic & Data Fetching
            analysis = analyze_code(code)
            issues = check_issues(code)
            good_practices = check_good_practices(code)
            quality_score = calculate_quality_score(issues)
            suggestions = generate_suggestions(issues)
            questions = generate_questions(code)

            # --- Score Section ---
            st.subheader("⭐ Code Quality Score")
            st.metric(label="Quality Score", value=f"{quality_score}/100", delta=f"{quality_score - 100} pts")
            st.divider()

            # --- Main Analysis Columns ---
            col1, col2 = st.columns(2)

            with col1:
                st.subheader("📊 Code Analysis")
                st.write(f"Total Lines: {analysis['total_lines']}")
                st.write(f"Functions: {analysis['function_count']}")
                if analysis.get("long_lines"):
                    st.warning("Some lines exceed 80 characters")

            with col2:
                st.subheader("⚠️ Issues Found")
                if issues:
                    for i in issues:
                        st.error("• " + i)
                else:
                    st.success("No major issues found!")

            st.divider()

            # --- Good Practices Section ---
            st.subheader("✅ Good Practices")
            if good_practices:
                for g in good_practices:
                    st.success("• " + g)
            else:
                st.info("No specific good practices detected yet.")

            st.divider()

            # --- Suggestions & Questions ---
            col_sug, col_que = st.columns(2)

            with col_sug:
                st.subheader("💡 Suggestions")
                if suggestions:
                    for s in suggestions:
                        st.info("• " + s)
                else:
                    st.write("Code looks clean!")

            with col_que:
                st.subheader("🎯 Interview Questions")
                if questions:
                    for q in questions:
                        st.write("• " + q)
                else:
                    st.write("No questions generated.")
