import streamlit as st
import math 
def area_f2_to_diameter_in(area_ft2):
    diameter_ft=math.sqrt(4*area_ft2/math.pi)
    diameter_in=diameter_ft*12
    return diameter_in

st.title("HVAC Calculators")

cfm = st.number_input("CFM", value=1000)
velocity = st.number_input("Velocity (FPM)", value=800)

area = cfm / velocity


tab1, tab2, tab3 = st.tabs([
    "Duct Sizer",
    "Pipe",
    "Pump"
])

with tab1:
    st.write("Duct sizing")
    st.write(f"Required Area [sqft.]= {area:.2f}")
    tab11, tab12 = st.tabs([
        "Round Duct",
        "Rectangular Duct",
    ])
    with tab11:
        st.write(f"Required Duct Diameter [in] = {area_f2_to_diameter_in(area):.2f}.")
    with tab12:
        height = st.number_input("Height", value=10)
        st.write(f"Required Duct Width [in] = {area*144/height:.2f}.")
with tab2:
    st.write("Pipe sizing")

with tab3:
    st.write("Pump calculations")