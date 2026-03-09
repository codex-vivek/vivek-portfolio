import streamlit as st
import base64
import time

st.set_page_config(page_title="Vivek Kumar Yadav | AI Engineer", page_icon="🤖", layout="wide", initial_sidebar_state="collapsed")

# Inject Custom CSS for Premium Look
st.markdown("""
<style>
    /* Dark Theme & Typography */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=JetBrains+Mono:wght@400;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
        background-color: #04060D;
        color: #E2E8F0;
    }
    
    /* Glowing Text Effect */
    .hero-name {
        font-size: 5rem;
        font-weight: 700;
        background: linear-gradient(90deg, #00f5a0 0%, #4facfe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        line-height: 1.1;
        margin-bottom: 0px;
        padding-bottom: 0px;
    }
    
    .hero-subtitle {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.2rem;
        color: #00f5a0;
        margin-top: -5px;
        margin-bottom: 25px;
        letter-spacing: 2px;
    }
    
    /* Glassmorphism Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        padding: 25px;
        margin-bottom: 20px;
        transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 30px -10px rgba(0, 245, 160, 0.2);
        border-color: rgba(0, 245, 160, 0.3);
    }
    
    .card-title {
        font-size: 1.4rem;
        font-weight: 600;
        color: #ffffff;
        margin-bottom: 10px;
    }
    
    .tech-pill {
        display: inline-block;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        color: #00f5a0;
        background: rgba(0, 245, 160, 0.1);
        border: 1px solid rgba(0, 245, 160, 0.2);
        border-radius: 20px;
        padding: 4px 10px;
        margin-right: 8px;
        margin-bottom: 8px;
    }
    
    /* Progress Bars Customization */
    .stProgress > div > div > div > div {
        background-image: linear-gradient(90deg, #00f5a0, #4facfe);
    }
    
    /* Hide Streamlit components */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Helper function to load PDF
def get_pdf_download_link(pdf_path):
    try:
        with open(pdf_path, "rb") as f:
            pdf_bytes = f.read()
            b64 = base64.b64encode(pdf_bytes).decode()
            href = f'<a href="data:application/pdf;base64,{b64}" download="Vivek_Resume.pdf" style="text-decoration:none; color:#04060D; background:#00f5a0; padding:10px 20px; border-radius:4px; font-family:\'JetBrains Mono\', monospace; font-size:14px; font-weight:bold; letter-spacing:1px; display:inline-block; margin-top:15px; transition: 0.3s;">⬇ DOWNLOAD RESUME</a>'
            return href
    except Exception as e:
        return ""

# ---- HERO SECTION ----
col1, col2 = st.columns([1.5, 1])

with col1:
    st.markdown('<div class="hero-name">VIVEK KUMAR<br>YADAV</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-subtitle">> DATA ANALYST | AI & ML ENGINEER</div>', unsafe_allow_html=True)
    st.markdown("""
        B.Tech CS (AI & ML) graduate. I build real AI systems — from baby cry analyzers to fraud detection models. 
        Python-first developer with a strong foundation in data analysis and deploying live AI applications. 
        Always learning, always shipping.
    """, unsafe_allow_html=True)
    
    st.write("")
    col_btn1, col_btn2 = st.columns([1, 2])
    with col_btn1:
        st.write("🔗 [GitHub Profile](https://github.com/codex-vivek)")
        st.write("🔗 [LinkedIn Profile](https://www.linkedin.com/in/vivek-kumar-yadav-3a6b94257/)")
        st.write("🔗 [Kaggle Profile](https://www.kaggle.com/codewithvivek07)")
    with col_btn2:
        pdf_link = get_pdf_download_link("resume.pdf")
        if pdf_link:
            st.markdown(pdf_link, unsafe_allow_html=True)

with col2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    scol1, scol2 = st.columns(2)
    with scol1:
        st.metric(label="Live Apps", value="06", delta="Deployed")
        st.metric(label="Certifications", value="04", delta="AI/ML/Web")
    with scol2:
        st.metric(label="Experience", value="2+ Yrs", delta="Intern + Job")
        st.metric(label="GPA", value="7.6", delta="KMCLU")
    st.markdown('</div>', unsafe_allow_html=True)

st.divider()

# ---- SKILLS SECTION ----
st.markdown('<h2 style="color:#00f5a0; font-family:\'JetBrains Mono\', monospace;">&lt;Technical_Skills/&gt;</h2>', unsafe_allow_html=True)

skill_col1, skill_col2 = st.columns(2)

with skill_col1:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('**Python Programming**')
    st.progress(85)
    st.markdown('**Machine Learning (Scikit-learn, OpenCV)**')
    st.progress(70)
    st.markdown('**Data Analysis (Pandas, NumPy, SQL)**')
    st.progress(75)
    st.markdown('**Deep Learning (ANN, NLP Basics)**')
    st.progress(60)
    st.markdown('</div>', unsafe_allow_html=True)

with skill_col2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('**Streamlit App Development**')
    st.progress(80)
    st.markdown('**Web Dev (HTML, CSS, JavaScript)**')
    st.progress(65)
    st.markdown('**Tools & Version Control (Git, GitHub)**')
    st.progress(80)
    st.markdown('**Data Visualization (Matplotlib, Excel)**')
    st.progress(75)
    st.markdown('</div>', unsafe_allow_html=True)

st.divider()

# ---- PROJECTS SECTION ----
st.markdown('<h2 style="color:#00f5a0; font-family:\'JetBrains Mono\', monospace;">&lt;Deployed_AI_Models/&gt;</h2>', unsafe_allow_html=True)

projects = [
    {
        "title": "Baby Cry Voice Analyzer",
        "desc": "AI app predicts a baby's need from cry audio. Fully live and accessible worldwide.",
        "tech": ["Python", "Streamlit", "ML", "Audio"],
        "link": "https://ai-based-baby-cry-voice-need-analyzer-ftnzfh6prcspoukirahpln.streamlit.app/"
    },
    {
        "title": "Data Analysis Agent",
        "desc": "Upload any CSV — auto generates full EDA, charts, and summary statistics instantly without code.",
        "tech": ["Python", "Pandas", "Streamlit"],
        "link": "https://codex-vivek-data-analysis-agent-app-jpesyd.streamlit.app/"
    },
    {
        "title": "Real-Time Attendance System",
        "desc": "Face-recognition attendance system with real-time marking and automatic report generation.",
        "tech": ["Python", "OpenCV", "Streamlit"],
        "link": "https://codex-vivek-real-time-attendance-system-app-teuytl.streamlit.app/"
    },
    {
        "title": "NIRF Rank Predictor",
        "desc": "Random Forest model predicts university scores with feature importance analysis and clean UI.",
        "tech": ["Python", "Random Forest", "Web"],
        "link": "https://nirf-frontend.vercel.app"
    },
    {
        "title": "PDF Word Search Utility",
        "desc": "Upload any PDF and search keywords — instantly returns all matching page numbers with context.",
        "tech": ["Python", "PyPDF2", "Streamlit"],
        "link": "https://pdfwordsearchapp-uecczjatwc8r7pimopmwft.streamlit.app/"
    },
    {
        "title": "WiFi QR Generator",
        "desc": "Instantly generates WiFi QR codes — connect any device without ever typing a password again.",
        "tech": ["Python", "qrcode", "Streamlit"],
        "link": "https://wifi-qr-app-cktbtdgyepnvltocwqvcuv.streamlit.app/"
    }
]

# Display projects in 3 columns
p_cols = st.columns(3)
for i, proj in enumerate(projects):
    with p_cols[i % 3]:
        tech_html = "".join([f'<span class="tech-pill">{t}</span>' for t in proj["tech"]])
        card_html = f"""
        <div class="glass-card" style="height: 100%;">
            <div class="card-title">{proj["title"]}</div>
            <p style="font-size: 0.9rem; color: #a0aec0; min-height: 80px;">{proj["desc"]}</p>
            <div style="margin-bottom: 15px;">{tech_html}</div>
            <a href="{proj["link"]}" target="_blank" style="color: #4facfe; text-decoration: none; font-family: 'JetBrains Mono', monospace; font-size: 0.85rem; font-weight:bold;">⇗ LIVE DEMO</a>
        </div>
        """
        st.markdown(card_html, unsafe_allow_html=True)

st.divider()

# ---- CONTACT & INTERACTIVE AI SECTION ----
st.markdown('<h2 style="color:#00f5a0; font-family:\'JetBrains Mono\', monospace;">&lt;Contact_Module/&gt;</h2>', unsafe_allow_html=True)

c1, c2 = st.columns([1, 1])

with c1:
    st.markdown("""
        ### Let's Work Together!
        I'm actively seeking fresher Data Analyst or Python Developer opportunities.
        
        📧 **Email:** codewithvivek.ai@gmail.com  
        📞 **Phone:** +91 8787006508  
        📍 **Location:** Gurugram, India
    """)
    st.write("")
    
    # Mailto link button
    st.markdown("""
        <a href="mailto:codewithvivek.ai@gmail.com" style="display:inline-block; text-decoration:none; color:#04060D; background:linear-gradient(90deg, #00f5a0, #4facfe); padding:12px 24px; border-radius:4px; font-family:'JetBrains Mono', monospace; font-weight:bold; letter-spacing:1px; margin-top:10px;">
            ✉️ SEND DIRECT EMAIL
        </a>
    """, unsafe_allow_html=True)

with c2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('### 🤖 Ask AI About Vivek')
    st.write("Interact with this simulated AI agent to learn more about my background.")
    
    question = st.selectbox("Select a query to execute:", [
        "What are Vivek's core strengths?",
        "Tell me about his internship experience.",
        "What is his educational background?",
        "Why should we hire Vivek?"
    ])
    
    if st.button("Execute Query", type="primary"):
        with st.spinner("Analyzing profile data..."):
            time.sleep(1.5) # simulate processing
            if "strengths" in question:
                st.success("Strong Python programming skills. High proficiency in Streamlit framing. Hands-on experience with deploying end-to-end Machine Learning pipelines.")
            elif "internship" in question:
                st.info("Vivek worked as an AI Intern at Kodacy Hub & Softpro India, where he built NLP pipelines, experimented with ANNs, and won the 'Best Performance Award'.")
            elif "educational" in question:
                st.info("He holds a B.Tech in Computer Science (AI & ML) from KMCLU, Lucknow, graduating with a 7.63 CGPA. He also completed a Diploma in CS Engineering.")
            else:
                st.success("He is a proactive builder with 6 LIVE web applications. He knows how to bridge the gap between data science and real-world software engineering!")
    
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<div style="text-align: center; margin-top: 50px; font-family: 'JetBrains Mono', monospace; color: rgba(255,255,255,0.3); font-size: 10px;">
    BUILT WITH PYTHON AND STREAMLIT | © 2026 VIVEK KUMAR YADAV
</div>
""", unsafe_allow_html=True)
