import streamlit as st
import langchain_helper

st.set_page_config(
    page_title="AI Medical Assistant",
    page_icon="🩺",
    layout="centered"
)

st.title("🩺 AI Medical Assistant")
st.markdown("""
This assistant answers **only medical-related questions**.

⚠️ Educational use only.  
It does NOT provide final diagnosis or replace a doctor.
""")

# ---------------- Sidebar Patient Info ----------------
st.sidebar.title("Patient Information")

name = st.sidebar.text_input("Patient Name")
age = st.sidebar.number_input("Age", min_value=0, max_value=120, value=25)
gender = st.sidebar.selectbox("Gender", ["Male", "Female", "Other"])
symptoms = st.sidebar.text_area("Symptoms / Health Concern")

st.divider()

query = st.text_area("Describe your medical question:")

if st.button("Consult Medical Assistant"):
    if not query.strip():
        st.warning("Please enter a medical question.")
    else:
        with st.spinner("Analyzing your concern safely..."):
            try:
                patient_data = {
                    "name": name,
                    "age": age,
                    "gender": gender,
                    "symptoms": symptoms,
                    "query": query
                }

                response = langchain_helper.medical_assistant(patient_data)

                st.success("Medical Guidance")
                st.markdown(response)

            except Exception as e:
                st.error("Ollama request failed. Make sure Ollama is running and the configured model is downloaded.")
                st.exception(e)
