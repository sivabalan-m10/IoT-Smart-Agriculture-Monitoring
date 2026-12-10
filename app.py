from pathlib import Path
import random

import pandas as pd
import streamlit as st

from src.inference import predict_image

st.set_page_config(page_title="Smart Agriculture Monitor", page_icon="🌱", layout="wide")
st.title("🌱 Smart Agriculture Monitoring")
st.caption("Starter prototype: leaf-image inference + clearly labelled simulated sensor readings.")

with st.sidebar:
    st.header("Model settings")
    model_path = st.text_input("YOLO model weights", value="models/best.pt")
    st.info("Use a YOLOv11 model trained on your own leaf-disease dataset. Generic pretrained weights do not identify plant diseases reliably.")

left, right = st.columns(2)
with left:
    st.subheader("Leaf disease detection")
    uploaded = st.file_uploader("Upload a leaf image", type=["jpg", "jpeg", "png"])
    if uploaded:
        st.image(uploaded, caption="Uploaded leaf image", use_container_width=True)
        if st.button("Analyze image", type="primary"):
            weights = Path(model_path)
            if not weights.exists():
                st.error(f"Model weights not found: {weights}. Add your trained weights at this path.")
            else:
                with st.spinner("Running YOLO inference..."):
                    try:
                        result_image, detections = predict_image(uploaded.getvalue(), str(weights))
                        st.image(result_image, caption="Detection output", use_container_width=True)
                        if detections:
                            st.dataframe(pd.DataFrame(detections), use_container_width=True)
                        else:
                            st.warning("No detections returned by the model.")
                    except Exception as exc:
                        st.error(f"Inference failed: {exc}")

with right:
    st.subheader("Field sensor monitoring")
    st.warning("Demo data only — these values are simulated, not read from physical IoT hardware.")
    readings = {
        "Soil moisture (%)": round(random.uniform(25, 70), 1),
        "Temperature (°C)": round(random.uniform(22, 38), 1),
        "Humidity (%)": round(random.uniform(35, 85), 1),
    }
    for label, value in readings.items():
        st.metric(label, value)
    if st.button("Refresh demo readings"):
        st.rerun()

st.divider()
st.caption("Next integration steps: connect a real sensor/microcontroller, persist readings, and deploy using an AWS service after credentials and architecture are configured.")
