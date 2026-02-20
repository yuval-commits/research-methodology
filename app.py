import streamlit as st
import google.generativeai as genai

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="AI Research Methodology Recommender",
    page_icon="🧪",
    layout="wide"
)

# ----------------------------
# STYLING (NO BG CHANGE)
# ----------------------------
st.markdown("""
<style>
button {
    border-radius: 10px !important;
    transition: all 0.3s ease-in-out !important;
}
button:hover {
    transform: scale(1.05);
    box-shadow: 0px 0px 12px rgba(100, 0, 255, 0.6);
}
.fade-in {
    animation: fadeIn 0.8s ease-in;
}
@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# LOAD GEMINI
# ----------------------------
try:
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
except:
    st.error("Add GEMINI_API_KEY in Streamlit Cloud → Settings → Secrets")
    st.stop()

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("models/gemini-2.5-flash")

# ----------------------------
# HEADER
# ----------------------------
st.markdown("<h1 class='fade-in'>🧪 AI Research Methodology Recommender</h1>", unsafe_allow_html=True)
st.markdown("Get AI-powered recommendations for the best study design based on your research objective.")

# ----------------------------
# INPUT SECTION
# ----------------------------
col1, col2 = st.columns([1, 1.6])

with col1:
    research_objective = st.text_area(
        "Research Objective",
        height=120,
        placeholder="e.g., Investigate the impact of remote work on employee productivity."
    )

    field = st.selectbox(
        "Field of Study",
        ["Social Sciences", "Medicine", "Engineering", "Business", "Computer Science", "Education", "Environmental Studies"]
    )

    data_availability = st.selectbox(
        "Data Availability",
        ["No Data Yet", "Small Dataset", "Large Dataset", "Access to Participants"]
    )

    budget = st.selectbox(
        "Budget Level",
        ["Low", "Moderate", "High"]
    )

    timeline = st.selectbox(
        "Time Constraint",
        ["Less than 3 months", "3-6 months", "6-12 months", "More than 1 year"]
    )

    ethical_sensitivity = st.checkbox("High Ethical Sensitivity (Human Subjects / Medical Data)")

    generate_btn = st.button("🔬 Recommend Methodology")

# ----------------------------
# GENERATION
# ----------------------------
if generate_btn:

    if not research_objective:
        st.warning("Please enter a research objective.")
        st.stop()

    with st.spinner("Analyzing and recommending methodology..."):

        prompt = f"""
You are an academic research advisor.

Research Objective:
{research_objective}

Field: {field}
Data Availability: {data_availability}
Budget: {budget}
Timeline: {timeline}
Ethical Sensitivity: {ethical_sensitivity}

Recommend the most appropriate research methodology.

Structure EXACTLY like this:

RECOMMENDED STUDY DESIGN:

WHY THIS METHOD FITS:

ALTERNATIVE METHODS:

DATA COLLECTION STRATEGY:

SAMPLE SIZE CONSIDERATION:

DATA ANALYSIS TECHNIQUES:

POTENTIAL BIASES:

LIMITATIONS:

ETHICAL CONSIDERATIONS:

TOOLS / SOFTWARE SUGGESTION:

CONFIDENCE SCORE (0-100):
"""

        response = model.generate_content(prompt)
        recommendation = response.text

    with col2:
        st.markdown("<div class='fade-in'>", unsafe_allow_html=True)

        st.subheader("📋 Research Methodology Recommendation")
        st.markdown(recommendation)

        # Simple confidence visualization
        confidence_score = min(len(research_objective) * 2, 100)
        st.subheader("📊 AI Confidence Indicator")
        st.progress(confidence_score)

        st.download_button(
            "⬇ Download Research Plan",
            recommendation,
            file_name="research_methodology_plan.txt",
            mime="text/plain"
        )

        if st.button("🔄 Regenerate Recommendation"):
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)