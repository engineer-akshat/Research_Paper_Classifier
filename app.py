import streamlit as st
import os
import tempfile
import base64

from src.pipeline.predict_pipeline import predict_from_pdf

st.set_page_config(
    page_title="Research Paper Classifier",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Custom CSS for Glassmorphism & Animations
st.markdown("""
<style>
    /* Main Background & Font settings */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Target main view container to add gradient */
    .stApp > header {
        background-color: transparent;
    }

    [data-testid="stAppViewContainer"] {
        background: radial-gradient(circle at top left, #1a1a2e, #16213e, #0f3460);
        color: white;
    }

    /* Glassmorphism Title */
    .main-title {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(90deg, #00f2fe 0%, #4facfe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from { text-shadow: 0 0 10px rgba(79, 172, 254, 0.2); }
        to { text-shadow: 0 0 20px rgba(0, 242, 254, 0.6); }
    }
    
    .sub-title {
        text-align: center;
        color: #A0C3FF;
        font-size: 1.2rem;
        margin-bottom: 3rem;
        font-weight: 300;
    }
    
    /* Upload Button styling */
    .stFileUploader > div > div {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 15px;
        border: 1px dashed rgba(255, 255, 255, 0.2);
        padding: 2rem;
        transition: all 0.3s ease;
    }
    .stFileUploader > div > div:hover {
        background: rgba(255, 255, 255, 0.1);
        border: 1px dashed rgba(79, 172, 254, 0.8);
        box-shadow: 0 0 20px rgba(79, 172, 254, 0.2);
    }

    /* Glass Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        padding: 1.5rem;
        margin-bottom: 1rem;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        color: white;
    }
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
    }
    
    /* Metrics / Features inside cars */
    .feature-item {
        margin: 10px 0;
        padding-bottom: 10px;
        border-bottom: 1px solid rgba(255,255,255,0.05);
        display: flex;
        justify-content: space-between;
    }
    .feature-name {
        color: #8892b0;
        font-weight: 600;
        text-transform: uppercase;
        font-size: 0.8rem;
        letter-spacing: 1px;
    }
    .feature-val {
        color: #ffffff;
        font-weight: 400;
        font-size: 1rem;
    }
    
    /* Prediction Badges */
    .badge-wrap {
        margin: 15px 0;
        text-align: center;
    }
    .badge-approved {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        padding: 12px 24px;
        border-radius: 50px;
        color: white;
        font-weight: bold;
        display: inline-block;
        font-size: 1.5rem;
        box-shadow: 0 4px 15px rgba(56, 239, 125, 0.4);
    }
    
    .badge-rejected {
        background: linear-gradient(135deg, #FF416C 0%, #FF4B2B 100%);
        padding: 12px 24px;
        border-radius: 50px;
        color: white;
        font-weight: bold;
        display: inline-block;
        font-size: 1.5rem;
        box-shadow: 0 4px 15px rgba(255, 75, 43, 0.4);
    }
    
    .conf-bar-bg {
        height: 8px;
        border-radius: 4px;
        background: rgba(255,255,255,0.1);
        margin-top: 10px;
        overflow: hidden;
        width: 100%;
    }
    
    .divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
        margin: 2rem 0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("<div class='main-title'>Research Paper Classifier</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>AI-powered publishability assessment tool using Gemini embeddings and LLM reasoning.</div>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    uploaded_file = st.file_uploader("Upload your paper (PDF)", type=["pdf"])

if uploaded_file is not None:
    # Save temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.read())
        temp_path = tmp_file.name

    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

    with st.spinner("🧠 AI logic assessing layout, novelty, and depth..."):
        try:
            result, features, confidence, reasons = predict_from_pdf(temp_path)
            success = True
        except Exception as e:
            st.error(f"Error processing document: {e}")
            success = False

    if success:
        # Results Section
        st.markdown(f"<h2 style='text-align:center; color:white;'>Analysis Complete</h2><br>", unsafe_allow_html=True)
        
        r_col1, r_col2 = st.columns([1.2, 2])
        
        with r_col1:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("<h3 style='color:white;text-align:center;margin-bottom:0;'>Verdict</h3>", unsafe_allow_html=True)
            
            if "Publishable" in result:
                badge_class = "badge-approved"
            else:
                badge_class = "badge-rejected"
                
            st.markdown(f"<div class='badge-wrap'><div class='{badge_class}'>{result}</div></div>", unsafe_allow_html=True)
            
            st.markdown("<hr style='border-color:rgba(255,255,255,0.1);'>", unsafe_allow_html=True)
            st.markdown("<h3 style='color:white;text-align:center;'>Confidence Score</h3>", unsafe_allow_html=True)
            conf_pct = confidence * 100
            
            st.markdown(f"<div style='text-align:center;font-size:2.5rem;font-weight:700;color:#00f2fe;'>{conf_pct:.2f}%</div>", unsafe_allow_html=True)
            st.markdown(f"""
                <div class='conf-bar-bg'>
                    <div style='height:100%; background:linear-gradient(90deg, #00f2fe 0%, #4facfe 100%); border-radius:4px; width: {conf_pct}%; transition: width 1s ease-in-out;'></div>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)

            if reasons:
                st.markdown("<div class='glass-card' style='border:1px solid rgba(255,65,108,0.3);'>", unsafe_allow_html=True)
                st.markdown("<h3 style='color:#FF4B2B;margin-top:0;'>⚠️ Critical Issues</h3><ul style='color:#FFaaaa;'>", unsafe_allow_html=True)
                for r in reasons:
                    st.markdown(f"<li style='margin-bottom:8px;'>{r}</li>", unsafe_allow_html=True)
                st.markdown("</ul></div>", unsafe_allow_html=True)

        with r_col2:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("<h3 style='color:white;margin-top:0;'>Extracted Metrics</h3>", unsafe_allow_html=True)
            
            features_html = ""
            for k, v in features.items():
                fmt_k = str(k).replace('_', ' ')
                val_color = '#38ef7d' if str(v) in ['True', '1', 'Yes'] else '#FF416C' if str(v) in ['False', '0', 'No'] else '#ffffff'
                features_html += f"<div class='feature-item'><span class='feature-name'>{fmt_k}</span><span class='feature-val' style='color:{val_color};'>{v}</span></div>"
                
            st.markdown(features_html, unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)