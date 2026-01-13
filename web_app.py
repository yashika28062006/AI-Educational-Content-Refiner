import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

# ---------------- LOAD ENV ----------------
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---------------- LOAD PROMPT ----------------
with open("prompt.txt", "r") as file:
    prompt_template = file.read()

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Acadally | AI Content Refiner",
    page_icon="📚✨",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
/* Body & main padding */
body {
    background-color: #f0f8ff; /* light blue background */
}
.main {
    padding: 2rem;
}

/* Card style */
.card {
    background-color: #ffffff;
    padding: 1.5rem;
    border-radius: 15px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.1);
    margin-bottom: 1.5rem;
}

/* Header text */
.title {
    font-size: 2.8rem;
    font-weight: 700;
    color: #1f2937;
}
.subtitle {
    font-size: 1.2rem;
    color: #374151;
}

/* Output area */
.output {
    white-space: pre-wrap;
    line-height: 1.6;
    font-size: 1.05rem;
}

/* Buttons */
.stButton>button {
    background-color: #6366f1;
    color: white;
    font-size: 1.1rem;
    padding: 0.6rem 1rem;
    border-radius: 12px;
}
.stButton>button:hover {
    background-color: #4f46e5;
}

/* Textarea (input box) */
textarea {
    background-color: #fef3c7;  /* soft yellow background */
    color: #111827;              /* dark text */
    border-radius: 12px;
    padding: 0.5rem;
    font-size: 1rem;
    border: 1px solid #d1d5db;
}

/* Footer */
.footer {
    font-size: 0.9rem;
    color: #6b7280;
    text-align: center;
    margin-top: 2rem;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("<div class='title'>📚✨ AI Educational Content Refiner ✨📚</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Improve clarity, accuracy, and grade-level suitability of learning content using AI 🤖💡</div>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.header("📝 Content Details")
topic = st.sidebar.text_input("📌 Topic", placeholder="e.g. Photosynthesis")
grade = st.sidebar.text_input("🎓 Grade Level", placeholder="e.g. 7")
st.sidebar.markdown("---")
st.sidebar.markdown("🌟 Built for Ed-Tech Content QA")

# ---------------- INPUT CARD ----------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
content = st.text_area(
    "Paste the educational explanation ✏️",
    height=250,
    placeholder="Paste the explanation you want to refine..."
)
st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- BUTTON ----------------
refine = st.button("✨ Refine Content ✨", use_container_width=True)

# ---------------- OUTPUT ----------------
if refine:
    if not topic or not grade or not content:
        st.warning("⚠️ Please fill in all the fields.")
    else:
        final_prompt = prompt_template.format(
            topic=topic,
            grade=grade,
            content=content
        )

        with st.spinner("🧠 Analyzing and refining content..."):
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": final_prompt}],
                temperature=0.5
            )

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### ✨ Refined Content 🚀")
        st.markdown(
            f"<div class='output'>{response.choices[0].message.content}</div>",
            unsafe_allow_html=True
        )
        st.markdown("</div>", unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("<div class='footer'>© 2026 Yashika Sridhar | Built for Acadally Internship Project</div>", unsafe_allow_html=True)
