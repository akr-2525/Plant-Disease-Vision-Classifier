"""
app.py - AgriVision Streamlit frontend.

Run from the frontend/ directory:
    streamlit run app.py
"""
import logging

import streamlit as st
from PIL import Image

from api import APIError, generate_report, health_check, predict
from utils import confidence_color, severity_label

logging.basicConfig(level=logging.INFO)

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AgriVision AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS — no hardcoded backgrounds, fully theme-aware ─────────────────────────
st.markdown("""
<style>
.main-title {
    font-size: 2.4rem;
    font-weight: 700;
    color: #2e7d32;
    margin-bottom: 0;
}
.sub-title {
    font-size: 1rem;
    color: #888;
    margin-top: 0;
}
.section-divider {
    border: none;
    border-top: 2px solid rgba(128,128,128,0.3);
    margin: 1.2rem 0;
}
</style>
""", unsafe_allow_html=True)

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🌿 AgriVision AI")
    st.markdown(
        "Upload a leaf photo to get an AI-powered disease diagnosis, "
        "severity score, and treatment plan."
    )
    st.divider()
    st.markdown("#### Backend Status")
    try:
        health = health_check()
        if health.get("model_loaded"):
            st.success("✅ Backend online · Model loaded")
        else:
            st.warning("⚠️ Backend online — model still loading…")
    except APIError as e:
        st.error(f"❌ {e}")
    st.divider()
    st.markdown(
        "**Supported crops:** Apple · Blueberry · Cherry · Corn · Grape · "
        "Orange · Peach · Pepper · Potato · Raspberry · Soybean · Squash · "
        "Strawberry · Tomato"
    )
    st.divider()
    st.caption("AgriVision v1.0.0 · Local edition")

# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown('<p class="main-title">🌿 AgriVision AI</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-title">Automated Botanical Diagnostic System — '
    "EfficientNet + Dual-Stream Image Processing</p>",
    unsafe_allow_html=True,
)
st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# ── Upload + preview ───────────────────────────────────────────────────────────
upload_col, preview_col = st.columns([1, 1], gap="large")

with upload_col:
    st.markdown("### 📁 Upload Leaf Image")
    uploaded_file = st.file_uploader(
        "Choose a leaf image (JPEG, PNG, WebP, BMP)",
        type=["jpg", "jpeg", "png", "webp", "bmp"],
        help="Upload a clear, well-lit photo of a single leaf.",
    )

with preview_col:
    if uploaded_file is not None:
        st.markdown("### 🔍 Image Preview")
        try:
            img = Image.open(uploaded_file)
            st.image(img, use_container_width=True, caption=uploaded_file.name)
        except Exception:
            st.error("Cannot display this file. Please upload a valid image.")
            uploaded_file = None

st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# ── Predict ────────────────────────────────────────────────────────────────────
if uploaded_file is not None:
    if st.button("🔬 Run Diagnosis", type="primary", use_container_width=True):
        st.session_state.pop("result", None)
        st.session_state.pop("image_bytes", None)

        uploaded_file.seek(0)
        image_bytes = uploaded_file.read()
        filename = uploaded_file.name

        with st.spinner("Analysing leaf… this may take a few seconds on first run."):
            try:
                result = predict(image_bytes, filename)
                st.session_state["result"] = result
                st.session_state["image_bytes"] = image_bytes
                st.session_state["filename"] = filename
                st.rerun()
            except APIError as e:
                st.error(f"❌ {e}")
else:
    if "result" not in st.session_state:
        st.info("👆 Upload a leaf image above to get started.")

# ── Results ────────────────────────────────────────────────────────────────────
if "result" in st.session_state:
    result = st.session_state["result"]
    image_bytes = st.session_state.get("image_bytes")
    filename = st.session_state.get("filename", "upload")

    st.markdown("## 📊 Diagnostic Results")
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # ── Summary row ────────────────────────────────────────────────────────────
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🦠 Diagnosis", result["display_name"])

    conf = result["confidence"]
    conf_color = confidence_color(conf)
    with col2:
        st.markdown(
            f"**🎯 Confidence**  \n"
            f"<span style='color:{conf_color}; font-size:1.8rem; font-weight:700'>"
            f"{conf:.1f}%</span>",
            unsafe_allow_html=True,
        )

    sev = result["severity"]
    sev_lbl, sev_color = severity_label(sev)
    with col3:
        st.markdown(
            f"**⚠️ Severity**  \n"
            f"<span style='color:{sev_color}; font-size:1.8rem; font-weight:700'>"
            f"{sev:.1f}%</span>  \n"
            f"<span style='color:{sev_color}'>{sev_lbl}</span>",
            unsafe_allow_html=True,
        )

    with col4:
        st.metric("🌱 Healthy?", "Yes ✅" if result["is_healthy"] else "No ❌")

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # ── Top 3 ──────────────────────────────────────────────────────────────────
    with st.expander("🏆 Top 3 Predictions", expanded=True):
        medals = ["🥇", "🥈", "🥉"]
        for i, pred in enumerate(result["top_3"], start=1):
            c1, c2 = st.columns([4, 1])
            with c1:
                st.markdown(f"{medals[i-1]} **{pred['display_name']}**")
                st.progress(pred["confidence"] / 100)
            with c2:
                st.metric("", f"{pred['confidence']:.1f}%")

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # ── Description · Prevention · Treatment ──────────────────────────────────
    left, right = st.columns([1, 1], gap="large")

    with left:
        st.markdown("### 📖 Disease Description")
        st.info(result["description"])

        st.markdown("### 🛡️ Prevention")
        st.info(result["prevention"])

    with right:
        st.markdown("### 💊 Treatment Plan")
        for i, step in enumerate(result["treatment"], start=1):
            st.success(f"**Step {i}:** {step}")

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # ── PDF download ───────────────────────────────────────────────────────────
    st.markdown("### 📄 Download Diagnostic Report")
    st.markdown(
        "Generate a full AgriVision PDF with image pipeline visualisations, "
        "results, and treatment recommendations."
    )

    if st.button("📥 Generate & Download PDF", use_container_width=True):
        if image_bytes is None:
            st.warning("Image data not available. Please re-upload and predict again.")
        else:
            with st.spinner("Generating PDF report…"):
                try:
                    payload = dict(result)
                    payload["filename"] = filename
                    pdf_bytes = generate_report(image_bytes, filename, payload)
                    safe_name = filename.rsplit(".", 1)[0]
                    pdf_filename = f"AgriVision_Report_{safe_name}.pdf"
                    st.success("✅ PDF ready — click below to download.")
                    st.download_button(
                        label=f"⬇️ Download {pdf_filename}",
                        data=pdf_bytes,
                        file_name=pdf_filename,
                        mime="application/pdf",
                        use_container_width=True,
                    )
                except APIError as e:
                    st.error(f"❌ PDF generation failed: {e}")

    st.caption(f"⏱ Inference time: {result['inference_time_ms']:.1f} ms")
