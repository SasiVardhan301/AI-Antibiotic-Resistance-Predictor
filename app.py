import streamlit as st
import pickle
from predict import predict, suggest_antibiotics

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="AI Antibiotic Advisor", page_icon="🧠")

# =========================
# TITLE
# =========================
st.title("🧠 AI Antibiotic Resistance Advisor")
st.markdown("### Helping choose effective antibiotics using AI")

st.divider()

# =========================
# LOAD DATA
# =========================
try:
    bacteria_list = pickle.load(open("bacteria_list.pkl","rb"))
    bacteria_list = [b for b in bacteria_list if isinstance(b, str) and len(b) > 3]
    bacteria_list = sorted(bacteria_list)
except:
    st.error("❌ Error loading bacteria list. Run model.py first.")
    st.stop()

# =========================
# INPUT SECTION
# =========================
st.subheader("🔬 Input")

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
        st.write("This antibiotic may not be effective.")
    elif result == "Susceptible":
        st.success("✅ Susceptible")
        st.write("This antibiotic is likely effective.")
    elif result == "Intermediate":
        st.warning("⚠️ Intermediate")
        st.write("Effectiveness may vary.")
    else:
        st.warning("Invalid input. Try another selection.")

# =========================
# SUGGESTION
# =========================
st.subheader("💊 Smart Recommendation")

if st.button("Suggest Best Antibiotics"):
    with st.spinner("Finding best options..."):
        suggestions = suggest_antibiotics(bacteria)

    if suggestions:
        st.success("Recommended Antibiotics:")
        for s in suggestions:
            st.write("✔️", s)
    else:
        st.warning("No effective antibiotics found.")

# =========================
# FOOTER
# =========================
st.divider()
st.caption("⚡ AI-powered clinical decision support prototype")