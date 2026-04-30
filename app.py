import streamlit as st
from llm_engine import analyze_symptoms
import pandas as pd
st.markdown("""
<style>
.main-card {
    background: #111827;
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0 0 25px rgba(0,0,0,0.5);
}
</style>
""", unsafe_allow_html=True)

st.title("Swasthya connect")

st.warning(
"This tool provides general health suggestions only. "
"It is NOT a medical diagnosis."
)

symptoms = st.text_area(
    "Enter your symptoms (comma separated)",
    placeholder="fever, headache, cough"
)

if st.button("Analyze Symptoms"):

    if symptoms.strip() == "":
        st.error("Please enter symptoms")

    else:
        with st.spinner("Analyzing symptoms..."):

            result = analyze_symptoms(symptoms)

            st.subheader("Health Suggestions")
            st.write(result)

from maps import get_nearby_hospitals

location = st.text_input("Enter your city")

if st.button("Find Nearby Hospitals"):

    hospitals = get_nearby_hospitals(location)
    st.write("DEBUG OUTPUT:", hospitals)

    if not hospitals:
        st.error("No hospitals found or check city name")

    else:
        st.subheader("Nearby Hospitals")
        

        
        for h in hospitals:
            st.write(f" {h['name']} - {h['address']}")

