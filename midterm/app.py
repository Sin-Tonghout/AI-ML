import json
import pickle
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="CIC-MalMem-2022 Malware Memory Classifier",
    page_icon="🛡️",
    layout="wide",
)

MODEL_PATH = Path("model.pkl")
META_PATH = Path("model_metadata.json")


@st.cache_resource
def load_artifacts():
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    with open(META_PATH, "r", encoding="utf-8") as f:
        meta = json.load(f)
    return model, meta


st.title("🛡️ CIC-MalMem-2022 Malware Memory Forensics Classifier")
st.caption(
    "ITE310 Midterm Bonus Deployment — Live inference via serialized scikit-learn Pipeline + Tuned XGBoost (`model.pkl`)"
)

if not MODEL_PATH.exists() or not META_PATH.exists():
    st.error("Missing `model.pkl` or `model_metadata.json`. Run `cic_malmem_2022_midterm.ipynb` first.")
    st.stop()

model, meta = load_artifacts()
feature_names = meta["feature_names"]
class_names = meta["class_names"]
medians = meta["feature_medians"]
sample_rows = meta["sample_rows"]
metrics = meta["metrics"]

# Sidebar metrics overview
with st.sidebar:
    st.header("📊 Serialized Model Summary")
    st.metric("Test Accuracy", f"{metrics['test_accuracy'] * 100:.2f}%")
    st.metric("Test Macro F1", f"{metrics['test_macro_f1'] * 100:.2f}%")
    st.metric("5% Missing-NaN Test Acc", f"{metrics['missing_5pct_test_accuracy'] * 100:.2f}%")
    st.markdown("---")
    st.markdown("**Classes:** " + ", ".join(class_names))
    st.markdown(f"**Input Features:** {len(feature_names)}")
    st.markdown("**Pipeline:** `SimpleImputer(median)` → `VarianceThreshold` → `StandardScaler` → `XGBClassifier`")

tab1, tab2 = st.tabs(["🔍 Single Memory Snapshot", "📂 Batch CSV Inference"])

with tab1:
    st.subheader("Inspect or Simulate a Memory Snapshot")
    col_left, col_right = st.columns([1.2, 1.0], gap="large")

    with col_left:
        preset_choice = st.selectbox(
            "Load an unseen test sample preset (or start from training medians):",
            ["Training Medians"] + [f"Sample: {cls}" for cls in class_names],
        )
        if preset_choice == "Training Medians":
            base_row = dict(medians)
        else:
            chosen_cls = preset_choice.replace("Sample: ", "")
            base_row = dict(sample_rows[chosen_cls])

        simulate_missing = st.checkbox(
            "Simulate missing sensor values (inject NaNs into 5 key Volatility features to test SimpleImputer)",
            value=False,
        )

        key_features = [
            "svcscan.nservices",
            "svcscan.kernel_drivers",
            "dlllist.avg_dlls_per_proc",
            "handles.avg_handles_per_proc",
            "handles.nhandles",
            "ldrmodules.not_in_load_avg",
            "malfind.ninjections",
            "pslist.nproc",
            "pslist.avg_threads",
            "psxview.not_in_pslist_false_avg",
            "callbacks.ncallbacks",
            "modules.nmodules",
        ]

        st.markdown("#### Key Volatility Forensic Features (editable)")
        edited = dict(base_row)
        c1, c2 = st.columns(2)
        for i, feat in enumerate(key_features):
            target_col = c1 if i % 2 == 0 else c2
            val = float(edited.get(feat, 0.0))
            edited[feat] = target_col.number_input(
                feat,
                value=val,
                format="%.4f" if "avg" in feat or not val.is_integer() else "%.1f",
                key=f"inp_{preset_choice}_{feat}",
            )

        input_df = pd.DataFrame([edited], columns=feature_names)
        if simulate_missing:
            for m_feat in key_features[:5]:
                input_df.loc[0, m_feat] = np.nan
            st.warning(f"Injected `NaN` into: {', '.join(key_features[:5])}")

    with col_right:
        st.markdown("#### Live Prediction Result")
        pred_idx = int(model.predict(input_df)[0])
        probs = model.predict_proba(input_df)[0]
        pred_label = class_names[pred_idx]
        confidence = float(probs[pred_idx])

        if pred_label == "Benign":
            st.success(f"**Predicted Class:** {pred_label} ({confidence * 100:.2f}% confidence)")
        else:
            st.error(f"**Predicted Malware Family:** {pred_label} ({confidence * 100:.2f}% confidence)")

        prob_df = pd.DataFrame(
            {"Family": class_names, "Probability": probs}
        ).set_index("Family")
        st.bar_chart(prob_df)
        st.dataframe(prob_df.style.format({"Probability": "{:.4f}"}), use_container_width=True)

with tab2:
    st.subheader("Batch Malware Family Prediction from CSV")
    st.write(
        "Upload a CSV containing the 55 CIC-MalMem-2022 Volatility numeric features "
        "(`Category` and `Class` columns are automatically ignored if included)."
    )
    uploaded = st.file_uploader("Upload CSV file", type=["csv"])
    if uploaded is not None:
        raw_df = pd.read_csv(uploaded)
        missing_cols = [c for c in feature_names if c not in raw_df.columns]
        if missing_cols:
            st.error(f"Uploaded CSV is missing required columns: {missing_cols[:10]}")
        else:
            X_batch = raw_df[feature_names]
            preds = model.predict(X_batch)
            probs = model.predict_proba(X_batch)
            out_df = raw_df.copy()
            out_df["Predicted_Family"] = [class_names[int(i)] for i in preds]
            out_df["Confidence"] = probs.max(axis=1).round(4)

            st.success(f"Processed {len(out_df):,} rows successfully.")
            st.bar_chart(out_df["Predicted_Family"].value_counts())
            st.dataframe(out_df.head(25), use_container_width=True)
            st.download_button(
                "Download Predictions CSV",
                data=out_df.to_csv(index=False).encode("utf-8"),
                file_name="cic_malmem_predictions.csv",
                mime="text/csv",
            )
