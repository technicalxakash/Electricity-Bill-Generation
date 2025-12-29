from fpdf import FPDF
import os

def generate_pdf(customer, month, units, amount):
    if not os.path.exists("bills"):
        os.makedirs("bills")

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, "ELECTRICITY BILL", ln=True, align="C")
    pdf.ln(10)

    pdf.cell(200, 10, f"Customer Name : {customer}", ln=True)
    pdf.cell(200, 10, f"Billing Month : {month}", ln=True)
    pdf.cell(200, 10, f"Units Consumed: {units:.2f} kWh", ln=True)
    pdf.cell(200, 10, f"Amount Payable: Rs. {amount}", ln=True)

    file_path = f"bills/{customer}_{month}.pdf"
    pdf.output(file_path)

    return file_path
