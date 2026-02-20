import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
import tempfile

from data_ingestion import generate_health_data
from anomaly_detector import detect_anomalies
from temporal_compressor import compress_temporal_data
from memory_manager import create_dual_memory
from health_drift_engine import calculate_health_drift
from health_index_engine import calculate_health_index


# -------------------------------------------
# PAGE CONFIG
# -------------------------------------------
st.set_page_config(
    page_title="ChronoCare Pulse",
    layout="wide"
)

# -------------------------------------------
# DARK PREMIUM THEME
# -------------------------------------------
st.markdown("""
<style>
.stApp {
    background-color: #0e1117;
    color: white;
}
h1, h2, h3 {
    color: #2ecc71;
}
div.stButton > button {
    background-color: #2ecc71;
    color: black;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


# -------------------------------------------
# AI SUMMARY FUNCTION
# -------------------------------------------
def generate_ai_summary(health_index, drift, anomaly_count):

    if health_index > 75:
        return "The patient's long-term health indicators remain stable with minimal deterioration trends."

    elif health_index > 50:
        return "Moderate physiological variability detected. Preventive monitoring and lifestyle optimization recommended."

    else:
        return "Significant instability detected across core health indicators. Clinical evaluation is strongly advised."


# -------------------------------------------
# PDF REPORT FUNCTION
# -------------------------------------------
def generate_pdf_report(health_index, drift, summary):

    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    doc = SimpleDocTemplate(temp_file.name)
    elements = []
    styles = getSampleStyleSheet()

    elements.append(Paragraph("ChronoCare Pulse Health Report", styles["Heading1"]))
    elements.append(Spacer(1, 0.5 * inch))

    elements.append(Paragraph(f"Health Stability Index: {health_index}", styles["Normal"]))
    elements.append(Paragraph(f"Drift Score: {drift['drift_score']}", styles["Normal"]))
    elements.append(Spacer(1, 0.3 * inch))

    elements.append(Paragraph("AI Medical Summary:", styles["Heading2"]))
    elements.append(Paragraph(summary, styles["Normal"]))

    doc.build(elements)

    return temp_file.name


# -------------------------------------------
# HEADER
# -------------------------------------------
st.title("💎 ChronoCare Pulse")
st.caption("Proactive Health Stability Intelligence Platform")

st.markdown("---")

# -------------------------------------------
# PATIENT PROFILE CARD
# -------------------------------------------
st.markdown("### 👤 Patient Profile")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("**Name:** John Doe")

with col2:
    st.info("**Age:** 34")

with col3:
    st.info("**Device:** SmartWear Pro X")

st.markdown("---")

# -------------------------------------------
# GENERATE REPORT BUTTON
# -------------------------------------------
if st.button("Generate Health Report"):

    # Data Processing
    data = generate_health_data()
    anomalies = detect_anomalies(data)
    compressed = compress_temporal_data(data)
    memory = create_dual_memory(compressed, anomalies)

    drift = calculate_health_drift(compressed)
    health_index = calculate_health_index(memory, drift)

    # -------------------------------------------
    # HEALTH STABILITY INDEX GAUGE
    # -------------------------------------------
    st.subheader("🫀 Health Stability Index")

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=health_index,
        title={'text': "Stability Score"},
        gauge={
            'axis': {'range': [0, 100]},
            'steps': [
                {'range': [0, 40], 'color': "#ff4b4b"},
                {'range': [40, 70], 'color': "#ffa600"},
                {'range': [70, 100], 'color': "#2ecc71"},
            ],
        }
    ))

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # -------------------------------------------
    # WEEKLY TREND
    # -------------------------------------------
    st.subheader("📊 Weekly Heart Rate Trend")

    df = pd.DataFrame(compressed)

    trend_fig = px.line(
        df,
        x="week",
        y="avg_heart_rate",
        title="Heart Rate Stability Trend"
    )

    st.plotly_chart(trend_fig, use_container_width=True)

    st.markdown("---")

    # -------------------------------------------
    # ANOMALY HEATMAP
    # -------------------------------------------
    st.subheader("🔥 Anomaly Distribution Heatmap")

    anomaly_df = pd.DataFrame(anomalies)

    if not anomaly_df.empty:
        heatmap = px.density_heatmap(
            anomaly_df,
            x="day",
            y="heart_rate",
            title="Heart Rate Spike Clusters"
        )
        st.plotly_chart(heatmap, use_container_width=True)
    else:
        st.success("No major anomaly clusters detected.")

    st.markdown("---")

    # -------------------------------------------
    # AI MEDICAL SUMMARY
    # -------------------------------------------
    st.subheader("🤖 AI Medical Summary")

    summary = generate_ai_summary(health_index, drift, len(anomalies))
    st.write(summary)

    st.markdown("---")

    # -------------------------------------------
    # EXECUTIVE ALERT
    # -------------------------------------------
    st.subheader("📝 Executive Health Alert")

    if health_index > 75:
        st.success("Health stability is strong with minor variations.")
    elif health_index > 50:
        st.warning("Moderate fluctuations detected. Preventive adjustments recommended.")
    else:
        st.error("High instability detected. Clinical consultation advised.")

    st.markdown("---")

    # -------------------------------------------
    # PDF DOWNLOAD
    # -------------------------------------------
    st.subheader("📄 Download Health Report")

    pdf_path = generate_pdf_report(health_index, drift, summary)

    with open(pdf_path, "rb") as f:
        st.download_button(
            label="Download PDF Report",
            data=f,
            file_name="ChronoCare_Pulse_Report.pdf",
            mime="application/pdf"
        )