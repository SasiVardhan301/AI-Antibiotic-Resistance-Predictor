import streamlit as st
from predict import predict, suggest_antibiotics

# PAGE CONFIG
st.set_page_config(page_title="AI Antibiotic Advisor", page_icon="🧠")

# TITLE
st.title("🧠 AI Antibiotic Resistance Advisor")
st.markdown("### Helping choose effective antibiotics using AI")

st.divider()

# =========================
# INPUT SECTION
# =========================
st.subheader("🔬 Input")

bacteria_list = [
    "escherichia coli",
    "klebsiella pneumoniae",
    "acinetobacter baumannii",
    "pseudomonas aeruginosa",
    "serratia marcescens",
    "proteus mirabilis",
    "morganella morganii",
    "enterobacter cloacae",
    "staphylococcus aureus"
]

bacteria = st.selectbox("Select Bacteria", bacteria_list)

antibiotics = [
    'AMX/AMP','AMC','CZ','FOX','CTX/CRO','IPM','GEN','AN',
    'Acide nalidixique','ofx','CIP','C','Co-trimoxazole',
    'Furanes','colistine'
]

antibiotic = st.selectbox("Select Antibiotic", antibiotics)

st.divider()

# =========================
# PREDICTION
# =========================
st.subheader("📊 Prediction")

if st.button("Predict Resistance"):
    with st.spinner("Analyzing..."):
        result = predict(bacteria, antibiotic)

    if result == "Resistant":
        st.error("❌ Resistant")
    elif result == "Susceptible":
        st.success("✅ Susceptible")
    elif result == "Intermediate":
        st.warning("⚠️ Intermediate")
    elif result == "Unknown Bacteria":
        st.warning("Unknown bacteria in model")
    else:
        st.warning("Invalid input")

# =========================
# SUGGESTION
# =========================
st.subheader("💊 Smart Recommendation")

if st.button("Suggest Best Antibiotics"):
    with st.spinner("Finding best options..."):
        suggestions = suggest_antibiotics(bacteria)

    if suggestions:
        for s in suggestions:
            st.success(s)
    else:
        st.warning("No effective antibiotics found")

# FOOTER
st.divider()
st.caption("⚡ AI-powered clinical decision support prototype")