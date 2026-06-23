import streamlit as st

st.title("Duct Area Calculator")

cfm = st.number_input("CFM", value=1000)
velocity = st.number_input("Velocity (FPM)", value=800)

area = cfm / velocity

st.write(f"Required Area = {area:.2f} sq ft")
tab1, tab2, tab3 = st.tabs([
    "Duct",
    "Pipe",
    "Pump"
])

with tab1:
    st.write("Duct sizing")

with tab2:
    st.write("Pipe sizing")

with tab3:
    st.write("Pump calculations")