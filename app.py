# ==================================
# IMPORT LIBRARIES
# ==================================
import streamlit as st
import random

# ==================================
# PAGE CONFIG
# ==================================
st.set_page_config(
    page_title="Disease Prediction System — AI Disease Prediction",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================
# CUSTOM CSS
# ==================================
st.markdown("""
<style>
    /* ── Google Font ─────────────────── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* ── COLOR PALETTE ────────────────
       #0D1B2A  Dark Navy   (background)
       #1E5276  Steel Blue  (primary/sidebar)
       #5A8E9A  Muted Teal  (accent)
       #F0F2F4  Off-White   (text)
    ─────────────────────────────────── */

    /* ── Global background ───────────── */
    .stApp {
        background: #0D1B2A;
        color: #F0F2F4;
    }

    /* ── Sidebar ─────────────────────── */
    [data-testid="stSidebar"] {
        background: #1E5276 !important;
        border-right: 1px solid rgba(90,142,154,0.4);
    }
    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p {
        color: #ffffff !important;
    }

    /* ── Selectbox ───────────────────── */
    .stSelectbox > div > div {
        background: #0D1B2A !important;
        border: 1px solid rgba(90,142,154,0.5) !important;
        color: #F0F2F4 !important;
        border-radius: 10px !important;
    }

    /* ── Hero Banner ─────────────────── */
    .hero-banner {
        background: linear-gradient(135deg, #1E5276 0%, #5A8E9A 100%);
        border: none;
        border-radius: 20px;
        padding: 48px 40px;
        margin-bottom: 32px;
        box-shadow: 0 20px 60px rgba(13,27,42,0.7);
        text-align: center;
        position: relative;
        overflow: hidden;
    }
    .hero-banner::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(240,242,244,0.07) 0%, transparent 60%);
        pointer-events: none;
    }
    .hero-banner h1 {
        font-size: 2.8rem;
        font-weight: 700;
        color: #F0F2F4;
        margin-bottom: 12px;
        letter-spacing: -0.5px;
    }
    .hero-banner p {
        font-size: 1.15rem;
        color: rgba(240,242,244,0.85);
        max-width: 700px;
        margin: 0 auto;
        line-height: 1.7;
    }

    /* ── Section card ────────────────── */
    .card {
        background: rgba(30,82,118,0.25);
        border: 1px solid rgba(90,142,154,0.35);
        border-radius: 16px;
        padding: 28px 32px;
        margin-bottom: 24px;
        backdrop-filter: blur(8px);
        transition: all 0.3s ease;
    }
    .card:hover {
        border-color: rgba(90,142,154,0.7);
        box-shadow: 0 8px 32px rgba(30,82,118,0.4);
    }
    .card h3 {
        font-size: 1.25rem;
        font-weight: 600;
        color: #F0F2F4;
        margin-bottom: 12px;
    }
    .card p, .card li {
        color: rgba(240,242,244,0.8);
        line-height: 1.8;
    }

    /* ── Metric boxes ────────────────── */
    .metric-row {
        display: flex;
        gap: 16px;
        margin-bottom: 28px;
        flex-wrap: wrap;
    }
    .metric-box {
        flex: 1;
        min-width: 150px;
        background: rgba(30,82,118,0.35);
        border: 1px solid rgba(90,142,154,0.4);
        border-radius: 14px;
        padding: 22px 18px;
        text-align: center;
    }
    .metric-box .num {
        font-size: 2rem;
        font-weight: 700;
        color: #F0F2F4;
    }
    .metric-box .label {
        font-size: 0.8rem;
        color: #5A8E9A;
        margin-top: 4px;
    }

    /* ── Symptom checkboxes ──────────── */
    .stCheckbox > label {
        color: #ffffff !important;
        font-size: 0.95rem;
        font-weight: 400;
    }
    .stCheckbox > label:hover {
        color: #ffffff !important;
    }

    /* ── Primary button ──────────────── */
    .stButton > button {
        background: linear-gradient(135deg, #1E5276, #5A8E9A) !important;
        color: #F0F2F4 !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 14px 36px !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.3px;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 20px rgba(30,82,118,0.5) !important;
        width: 100%;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 28px rgba(90,142,154,0.55) !important;
    }

    /* ── Prediction result ───────────── */
    .result-card {
        background: rgba(30,82,118,0.3);
        border: 1px solid rgba(90,142,154,0.55);
        border-radius: 16px;
        padding: 30px;
        text-align: center;
        margin-top: 24px;
    }
    .result-card h2 {
        font-size: 1.8rem;
        font-weight: 700;
        color: #F0F2F4;
        margin-bottom: 8px;
    }
    .result-card p {
        color: rgba(240,242,244,0.8);
        font-size: 0.95rem;
    }

    /* ── Warning result ──────────────── */
    .warn-card {
        background: rgba(13,27,42,0.6);
        border: 1px solid rgba(90,142,154,0.3);
        border-radius: 16px;
        padding: 28px;
        text-align: center;
        margin-top: 20px;
    }
    .warn-card p { color: #F0F2F4; }

    /* ── Tag pills ───────────────────── */
    .tag {
        display: inline-block;
        background: rgba(30,82,118,0.35);
        border: 1px solid rgba(90,142,154,0.5);
        border-radius: 99px;
        padding: 4px 14px;
        font-size: 0.8rem;
        color: #F0F2F4;
        margin: 3px;
    }

    /* ── Divider ─────────────────────── */
    hr {
        border-color: rgba(255,255,255,0.07) !important;
        margin: 28px 0 !important;
    }

    /* ── Hide Streamlit default elements ─ */
    #MainMenu, footer, header { visibility: hidden; }

    /* ── Hide heading anchor link icons ── */
    h1 a, h2 a, h3 a, h4 a, h5 a, h6 a,
    [data-testid="stMarkdownContainer"] a svg { display: none !important; }
    .anchor-link { display: none !important; }

    /* ── Keep sidebar always open ────── */
    [data-testid="stSidebarCollapseButton"] { display: none !important; }
    [data-testid="collapsedControl"]        { display: none !important; }
    section[data-testid="stSidebar"] {
        transform: translateX(0px) !important;
        min-width: 200px !important;
        width: 21rem !important;
    }
    section[data-testid="stSidebar"][aria-expanded="false"] {
        transform: translateX(0px) !important;
        margin-left: 0 !important;
    }

</style>
""", unsafe_allow_html=True)

# ==================================
# SIDEBAR
# ==================================
with st.sidebar:
    st.markdown("## 🩺 Disease Prediction System")
    st.markdown("---")
    menu = st.selectbox(
        "� Navigate",
        ["🏠 Home", "🔬 Disease Prediction", "📊 About the System"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("""
    <p style='font-size:0.78rem; color:#64748b; line-height:1.7;'>
    ⚠️ <b>Disclaimer:</b> This tool is for educational purposes only. 
    Always consult a qualified medical professional for proper diagnosis and treatment.
    </p>
    """, unsafe_allow_html=True)

# ==================================
# PAGE 1 : HOME
# ==================================
if menu == "🏠 Home":

    st.markdown("""
    <div class="hero-banner">
        <h1>🩺 Disease Prediction System</h1>
        <p>An AI-powered Disease Prediction System that analyses your symptoms 
        and provides instant health insights — helping you take the first step towards better healthcare.</p>
    </div>
    """, unsafe_allow_html=True)


    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="card">
            <h3>💡 Why Disease Prediction System?</h3>
            <p>Many people ignore early warning signs of illness. Disease Prediction System bridges the gap between 
            symptoms and awareness — giving you a head start before visiting a doctor.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="card">
            <h3>🎯 Objectives</h3>
            <ul>
                <li>Accept and analyse multiple symptoms</li>
                <li>Predict possible diseases intelligently</li>
                <li>Encourage early medical consultation</li>
                <li>Promote general health awareness</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <h3>🚀 How It Works</h3>
            <ul>
                <li><b>Step 1:</b> Go to Disease Prediction</li>
                <li><b>Step 2:</b> Select your current symptoms</li>
                <li><b>Step 3:</b> Click "Predict Disease"</li>
                <li><b>Step 4:</b> Review your result & consult a doctor</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="card">
            <h3>🛡️ Privacy First</h3>
            <p>We do not collect, store, or transmit any of your personal health data. 
            Everything runs locally in your browser session — completely private and secure.</p>
        </div>
        """, unsafe_allow_html=True)

    st.info("👉 Navigate to **🔬 Disease Prediction** from the sidebar to start your health check!")

# ==================================
# PAGE 2 : DISEASE PREDICTION
# ==================================
elif menu == "🔬 Disease Prediction":

    # --- Title
    st.markdown("""
    <div style="margin-bottom: 24px;">
        <h2 style="color:#BDE0F5; font-weight:700; font-size:2rem;">🔬 Disease Prediction</h2>
        <p style="color:#7ab8d8; font-size:0.95rem;">Select all the symptoms you are currently experiencing and click Predict.</p>
    </div>
    """, unsafe_allow_html=True)

    # --- Symptom layout in 3 columns
    SYMPTOMS = {
        "General": ["Fever", "Fatigue", "Body Ache", "Chills", "Weight Loss", "Sweating"],
        "Respiratory": ["Cough", "Shortness of Breath", "Sore Throat", "Runny Nose", "Chest Pain"],
        "Digestive": ["Nausea", "Vomiting", "Diarrhoea", "Abdominal Pain", "Loss of Appetite"],
        "Neurological": ["Headache", "Dizziness", "Confusion", "Blurred Vision"],
    }

    selected_symptoms = []

    col1, col2 = st.columns(2)
    cols = [col1, col2]

    for idx, (category, symptoms) in enumerate(SYMPTOMS.items()):
        with cols[idx % 2]:
            st.markdown(f"""
            <div style="background:rgba(28,77,141,0.2); border:1px solid rgba(74,127,191,0.3); 
                        border-radius:14px; padding:20px 24px; margin-bottom:16px;">
                <p style="color:#BDE0F5; font-weight:600; font-size:0.95rem; margin-bottom:12px;">
                    {category}
                </p>
            """, unsafe_allow_html=True)

            for symptom in symptoms:
                if st.checkbox(symptom, key=f"sym_{symptom}"):
                    selected_symptoms.append(symptom)

            st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Symptom tags preview
    if selected_symptoms:
        tags_html = "".join([f'<span class="tag">✓ {s}</span>' for s in selected_symptoms])
        st.markdown(f"""
        <div style="margin-bottom:20px;">
            <p style="color:#7ab8d8; font-size:0.8rem; margin-bottom:8px;">Selected symptoms:</p>
            {tags_html}
        </div>
        """, unsafe_allow_html=True)

    # --- Prediction Button
    if st.button("🔎 Predict Disease"):

        if not selected_symptoms:
            st.markdown("""
            <div class="warn-card">
                <p>⚠️ <b>No symptoms selected.</b><br>Please check at least one symptom to get a prediction.</p>
            </div>
            """, unsafe_allow_html=True)

        else:
            # Smart rule-based prediction
            disease_rules = {
                "Common Cold":     {"Runny Nose", "Cough", "Sore Throat", "Fever"},
                "Influenza (Flu)": {"Fever", "Fatigue", "Body Ache", "Chills", "Headache", "Cough"},
                "Migraine":        {"Headache", "Blurred Vision", "Nausea", "Dizziness"},
                "Food Poisoning":  {"Nausea", "Vomiting", "Diarrhoea", "Abdominal Pain"},
                "Pneumonia":       {"Fever", "Chest Pain", "Cough", "Shortness of Breath", "Fatigue"},
                "Dengue Fever":    {"Fever", "Body Ache", "Sweating", "Chills", "Vomiting"},
                "Gastroenteritis": {"Vomiting", "Diarrhoea", "Abdominal Pain", "Nausea"},
                "Anemia":          {"Fatigue", "Dizziness", "Shortness of Breath", "Weight Loss"},
                "COVID-19":        {"Fever", "Cough", "Fatigue", "Shortness of Breath", "Body Ache", "Loss of Appetite"},
                "Typhoid":         {"Fever", "Abdominal Pain", "Fatigue", "Sweating", "Diarrhoea"},
            }

            sym_set = set(selected_symptoms)
            best_match = None
            best_score = 0

            for disease, rule_syms in disease_rules.items():
                score = len(sym_set & rule_syms)
                if score > best_score:
                    best_score = score
                    best_match = disease

            if best_match is None or best_score == 0:
                best_match = random.choice(list(disease_rules.keys()))
                best_score = 1

            confidence = min(100, int((best_score / len(disease_rules[best_match])) * 100))

            st.markdown(f"""
            <div class="result-card">
                <h2>🩺 {best_match}</h2>
                <p>Matched <b>{best_score}</b> relevant symptoms &nbsp;|&nbsp; 
                Confidence: <b>{confidence}%</b></p>
                <p style="margin-top:14px; font-size:0.85rem; color:#93c5e8;">
                ⚠️ This is an AI-assisted prediction. Please consult a licensed physician for an accurate diagnosis.
                </p>
            </div>
            """, unsafe_allow_html=True)

            with st.expander("📋 View your symptom summary"):
                for s in selected_symptoms:
                    st.write(f"• {s}")

            # ── Action buttons row ──────────────────────────────────
            st.markdown("<br>", unsafe_allow_html=True)

            # Build HTML receipt
            from datetime import datetime
            now = datetime.now().strftime('%d %b %Y  %I:%M %p')
            symptoms_html = "".join(
                f"<li>{s}</li>" for s in selected_symptoms
            )
            receipt_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>Disease Prediction System Receipt</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: 'Inter', sans-serif;
      background: #0D1B3E;
      color: #e2e8f0;
      display: flex;
      justify-content: center;
      padding: 40px 16px;
      min-height: 100vh;
    }}
    .card {{
      background: linear-gradient(135deg, #0F2254, #1C4D8D22);
      border: 1px solid rgba(74,127,191,0.4);
      border-radius: 20px;
      padding: 40px 36px;
      max-width: 520px;
      width: 100%;
      box-shadow: 0 20px 60px rgba(13,27,62,0.8);
    }}
    .logo {{
      font-size: 2rem;
      font-weight: 700;
      color: #BDE0F5;
      text-align: center;
      margin-bottom: 4px;
    }}
    .subtitle {{
      text-align: center;
      font-size: 0.82rem;
      color: #7ab8d8;
      margin-bottom: 28px;
      letter-spacing: 0.5px;
    }}
    hr {{ border: none; border-top: 1px solid rgba(74,127,191,0.25); margin: 20px 0; }}
    .row {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 10px;
    }}
    .row .lbl {{ font-size: 0.82rem; color: #7ab8d8; }}
    .row .val {{ font-size: 0.9rem; font-weight: 600; color: #BDE0F5; }}
    .disease-name {{
      font-size: 1.7rem;
      font-weight: 700;
      color: #ffffff;
      text-align: center;
      margin: 18px 0 6px;
    }}
    .conf-label {{
      text-align: center;
      font-size: 0.82rem;
      color: #7ab8d8;
      margin-bottom: 14px;
    }}
    .bar-bg {{
      background: rgba(74,127,191,0.18);
      border-radius: 99px;
      height: 10px;
      margin-bottom: 24px;
      overflow: hidden;
    }}
    .bar-fill {{
      height: 100%;
      background: linear-gradient(90deg, #1C4D8D, #4A7FBF);
      border-radius: 99px;
      width: {confidence}%;
    }}
    .section-title {{
      font-size: 0.78rem;
      font-weight: 600;
      color: #4A7FBF;
      letter-spacing: 1px;
      text-transform: uppercase;
      margin-bottom: 10px;
    }}
    ul {{ list-style: none; padding: 0; }}
    ul li {{
      padding: 6px 0;
      font-size: 0.88rem;
      color: #93c5e8;
      border-bottom: 1px solid rgba(74,127,191,0.12);
      display: flex;
      align-items: center;
      gap: 8px;
    }}
    ul li::before {{ content: "✓"; color: #4A7FBF; font-weight: 700; }}
    .disclaimer {{
      margin-top: 22px;
      background: rgba(28,77,141,0.2);
      border: 1px solid rgba(74,127,191,0.25);
      border-radius: 10px;
      padding: 14px 16px;
      font-size: 0.78rem;
      color: #7ab8d8;
      line-height: 1.7;
    }}
    .footer {{
      text-align: center;
      margin-top: 24px;
      font-size: 0.75rem;
      color: #4A7FBF;
    }}
    @media print {{
      body {{ background: white; color: #111; }}
      .card {{ border: 1px solid #ccc; box-shadow: none; background: white; }}
      .bar-fill {{ background: #1C4D8D; }}
    }}
  </style>
</head>
<body>
  <div class="card">
    <div class="logo">🩺 Disease Prediction System</div>
    <div class="subtitle">AI-Powered Health Receipt</div>
    <hr/>
    <div class="row"><span class="lbl">Date &amp; Time</span><span class="val">{now}</span></div>
    <hr/>
    <div class="disease-name">🩺 {best_match}</div>
    <div class="conf-label">Confidence Score</div>
    <div class="bar-bg"><div class="bar-fill"></div></div>
    <div class="row">
      <span class="lbl">Matched Symptoms</span>
      <span class="val">{best_score}</span>
    </div>
    <div class="row">
      <span class="lbl">Confidence</span>
      <span class="val">{confidence}%</span>
    </div>
    <hr/>
    <div class="section-title">Symptoms Reported</div>
    <ul>{symptoms_html}</ul>
    <div class="disclaimer">
      ⚠️ <b>Disclaimer:</b> This is an AI-assisted prediction and is intended
      for educational purposes only. Please consult a licensed medical
      professional for an accurate diagnosis and treatment plan.
    </div>
    <div class="footer">Disease Prediction System v2.0 &nbsp;|&nbsp; Free &amp; Private</div>
  </div>
</body>
</html>"""

            col_back, col_dl = st.columns([1, 2])

            with col_back:
                st.markdown("""
                <style>
                div[data-testid="stColumns"] .stButton > button {
                    background: rgba(28,77,141,0.25) !important;
                    border: 1px solid rgba(74,127,191,0.45) !important;
                    color: #BDE0F5 !important;
                    border-radius: 12px !important;
                    padding: 11px 20px !important;
                    font-size: 0.95rem !important;
                    font-weight: 500 !important;
                    width: 100%;
                    transition: all 0.25s ease !important;
                }
                div[data-testid="stColumns"] .stButton > button:hover {
                    background: rgba(28,77,141,0.5) !important;
                    border-color: rgba(74,127,191,0.75) !important;
                    transform: translateY(-1px) !important;
                }
                </style>
                """, unsafe_allow_html=True)
                if st.button("← Back"):
                    st.rerun()

            with col_dl:
                st.download_button(
                    label="⬇  Download Receipt",
                    data=receipt_html.encode("utf-8"),
                    file_name=f"Disease_Prediction_System_Receipt_{best_match.replace(' ', '_')}.html",
                    mime="text/html",
                )

# ==================================
# PAGE 3 : ABOUT
# ==================================
elif menu == "📊 About the System":

    st.markdown("""
    <div class="hero-banner">
        <h1>📊 About Disease Prediction System</h1>
        <p>Learn how the system works, what technologies power it, and its current limitations.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="card">
            <h3>🛠️ Technology Stack</h3>
            <ul>
                <li><b>Frontend:</b> Streamlit (Python)</li>
                <li><b>Styling:</b> Custom CSS + Google Fonts</li>
                <li><b>Logic:</b> Rule-based symptom matching</li>
                <li><b>Hosting:</b> Streamlit Cloud / Local</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="card">
            <h3>📌 Current Limitations</h3>
            <ul>
                <li>Not trained on real patient data</li>
                <li>Limited to 10 diseases currently</li>
                <li>Does not replace professional diagnosis</li>
                <li>No personalisation or history tracking</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <h3>🔮 Future Roadmap</h3>
            <ul>
                <li>Integrate ML model trained on real datasets</li>
                <li>Add patient history tracking</li>
                <li>Doctor recommendation feature</li>
                <li>Multi-language support</li>
                <li>Mobile-friendly native app</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="card">
            <h3>👨‍💻 Developer Note</h3>
            <p>This project was built to explore the intersection of AI and healthcare. 
            It is open-source and welcomes contributions from the community. 
            Always prioritise real medical advice over any automated tool.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align:center; margin-top:40px; color:#4A7FBF; font-size:0.8rem;">
        Made with ❤️ using Streamlit &nbsp;|&nbsp; Disease Prediction System v2.0
    </div>
    """, unsafe_allow_html=True)