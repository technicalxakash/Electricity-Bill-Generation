import streamlit as st
import pandas as pd
import joblib

from bill_generator import calculate_monthly_bill
from pdf_bill import generate_pdf

# Load ML model
model = joblib.load("model.pkl")

st.set_page_config(page_title="Electricity Bill Generator", layout="centered")

st.title("🔌 ML-Based Monthly Electricity Bill Generator")

# -------------------------
# CUSTOMER DETAILS
# -------------------------
st.subheader("Customer Details")
customer = st.text_input("Customer Name")
month = st.selectbox(
    "Billing Month",
    ["January","February","March","April","May","June",
     "July","August","September","October","November","December"]
)

# -------------------------
# MACHINE DETAILS
# -------------------------
st.subheader("Machine / Meter Details")

voltage = st.number_input("Voltage (V)", 200.0, 260.0, 230.0)
current = st.number_input("Current (A)", 0.0, 50.0, 5.0)
power = st.number_input("Power (kW)", 0.1, 50.0, 1.5)
power_factor = st.number_input("Power Factor", 0.5, 1.0, 0.95)
frequency = st.number_input("Frequency (Hz)", 45.0, 55.0, 50.0)

days = st.number_input("Number of Days Used", 1, 31, 30)
hours_per_day = st.number_input("Hours Used Per Day", 1, 24, 8)

# -------------------------
# BILL GENERATION
# -------------------------
if st.button("Generate Electricity Bill"):
    if customer.strip() == "":
        st.error("Please enter customer name")
    else:
        # ML input as DataFrame (NO WARNING)
        ml_input = pd.DataFrame([{
            "Voltage (V)": voltage,
            "Current (A)": current,
            "Power (kW)": power,
            "Power_Factor": power_factor,
            "Frequency (Hz)": frequency
        }])

        # Prediction
        energy_per_hour = model.predict(ml_input)[0]
        monthly_energy = energy_per_hour * hours_per_day * days

        # Billing
        bill_amount = calculate_monthly_bill(
            monthly_energy,
            tariff=6,
            power_factor=power_factor
        )

        st.success("✅ Bill Generated Successfully")
        st.write(f"**Total Units Consumed:** {monthly_energy:.2f} kWh")
        st.write(f"**Total Bill Amount:** Rs. {bill_amount}")

        # PDF Generation
        pdf_path = generate_pdf(
            customer,
            month,
            monthly_energy,
            bill_amount
        )

        with open(pdf_path, "rb") as pdf_file:
            st.download_button(
                "📄 Download PDF Bill",
                pdf_file,
                file_name=pdf_path
            )
