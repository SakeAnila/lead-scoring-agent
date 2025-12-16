import streamlit as st
import pandas as pd
import os
import json
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "config.json")

with open(CONFIG_PATH, "r") as f:
    CONFIG = json.load(f)


WEIGHTS = CONFIG["weights"]
HUB_LOCATIONS = CONFIG["hub_locations"]
SENIOR_TITLES = CONFIG["senior_titles"]
SCIENCE_KEYWORDS = CONFIG["science_keywords"]
COMPANY_KEYWORDS = CONFIG["company_keywords"]

st.set_page_config(
    page_title="Lead Scoring Engine",
    layout="wide"
)

st.title("🔬 Lead Scoring Tool – 3D In-Vitro Models")
st.write(
    "This tool prioritizes potential customers based on role seniority, "
    "scientific intent, company readiness, and geographic relevance."
)
HUB_LOCATIONS = [
    "Cambridge, MA", "Boston, MA",
    "South San Francisco, CA",
    "Basel, Switzerland",
    "Cambridge, UK", "Oxford, UK"
]

SENIOR_TITLES = [
    "Director", "Head", "VP", "Vice President", "Principal"
]

SCIENCE_KEYWORDS = [
    "liver", "toxicity", "dili", "hepatic", "3d", "organ-on-chip"
]

COMPANY_KEYWORDS = [
    "series", "biotech", "grant", "venture", "funded"
]

def calculate_score(row):
    score = 0
    breakdown = []

    if any(t in row["Title"] for t in SENIOR_TITLES):
        score += WEIGHTS["role_fit"]
        breakdown.append(f"Role Fit (+{WEIGHTS['role_fit']})")

    if any(k in row["Key Signal"].lower() for k in SCIENCE_KEYWORDS):
        score += WEIGHTS["scientific_intent"]
        breakdown.append(f"Scientific Intent (+{WEIGHTS['scientific_intent']})")

    if any(k in row["Key Signal"].lower() for k in COMPANY_KEYWORDS):
        score += WEIGHTS["company_intent"]
        breakdown.append(f"Company Intent (+{WEIGHTS['company_intent']})")

    if row["Location"] in HUB_LOCATIONS:
        score += WEIGHTS["location"]
        breakdown.append(f"Hub Location (+{WEIGHTS['location']})")

    return min(score, 100), ", ".join(breakdown)

uploaded_file = st.file_uploader(
    "Upload Leads CSV",
    type=["csv"]
)

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    required_columns = [
        "Name", "Title", "Company",
        "Location", "HQ",
        "Key Signal", "LinkedIn"
    ]

    if not all(col in df.columns for col in required_columns):
        st.error("CSV is missing one or more required columns.")
        st.stop()
    scores = df.apply(calculate_score, axis=1, result_type="expand")
    df["Propensity Score"] = scores[0]
    df["Score Breakdown"] = scores[1]
    df = df.sort_values(by="Propensity Score", ascending=False)
    df["Rank"] = range(1, len(df) + 1)

    min_score = st.slider(
        "Minimum Probability Score",
        min_value=0,
        max_value=100,
        value=70,
        step=1
    )
    df = df[df["Propensity Score"] >= min_score]
    df = df.reset_index(drop=True)
    df["Rank"] = range(1, len(df) + 1)

    search = st.text_input("🔍 Search (e.g. Boston, Toxicology, Company)")

    if search:
        df = df[
            df.apply(
                lambda row: search.lower() in row.astype(str).str.lower().to_string(),
                axis=1
            )
        ]

    st.subheader("Ranked Leads")
    st.dataframe(df, use_container_width=True)
    st.download_button(
        label="⬇️ Download Ranked CSV",
        data=df.to_csv(index=False),
        file_name="ranked_leads.csv",
        mime="text/csv"
    )
else:
    st.info("Please upload your leads CSV to begin.")
