from chat import chat_loop
from txt2json import Extract_json
# from json2pdf import generate_patient_registration_form, get_value
import json
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors






if __name__ == "__main__":
    chat_loop()
    Extract_json("conversation.txt")
    # Load patient data from JSON file
    with open("patient_data.json", "r") as f:
        data = json.load(f)

    print(data)

    def get_value(key, blank="________________________"):
        """Fetch value from JSON or return underscores"""
        value = data.get(key, "").strip()
        return value if value else blank

    def generate_patient_registration_form(filename):
        c = canvas.Canvas(filename, pagesize=A4)
        width, height = A4

        # ===== Title Section =====
        # Centered main title
        title_text = "New Patient Registration Form"
        title_font = "Helvetica-Bold"
        title_size = 20
        c.setFont(title_font, title_size)
        text_width = c.stringWidth(title_text, title_font, title_size)
        c.drawString((width - text_width) / 2, height - 40, title_text)

        # Place the Medical Practice Name below and to the left of the title
        practice_name = "[Medical Practice Name]"
        practice_font = "Helvetica-Bold"
        practice_size = 16
        c.setFont(practice_font, practice_size)

        c.drawString(50, height - 65, practice_name)




        # ===== Patient Information Section =====
        c.setFillColor(colors.HexColor("#003366"))
        c.rect(40, height - 100, width - 80, 20, fill=True, stroke=False)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(45, height - 95, "PATIENT INFORMATION")

        c.setFillColor(colors.black)
        c.setFont("Helvetica", 10)
        y = height - 125
        lh = 18  # line height

        # Fixed X positions for columns
        x = {"col1": 60, "col2": 200, "col3": 350, "col4": 450}

        # Patient Info
        c.drawString(x["col1"], y, "Name (Last, First, Middle):")
        c.drawString(x["col2"], y, get_value("Full Name"))
        c.drawString(x["col3"], y, "Maiden:")
        c.drawString(x["col4"], y, get_value("Maiden","________"))
        y -= lh

        c.drawString(x["col1"], y, "Address:")
        c.drawString(x["col2"], y, get_value("Address"))
        c.drawString(x["col3"], y, get_value("City","________"))
        c.drawString(x["col4"], y, get_value("State","___") + " " + get_value("Zip","______"))
        y -= lh

        c.drawString(x["col1"], y, "DOB:")
        c.drawString(x["col2"], y, get_value("Date of Birth"))
        c.drawString(x["col3"], y, "SSN:")
        c.drawString(x["col4"], y, get_value("SSN","________"))
        y -= lh

        c.drawString(x["col1"], y, "Phone:")
        c.drawString(x["col2"], y, get_value("Phone Number"))
        c.drawString(x["col3"], y, "Email:")
        c.drawString(x["col4"], y, get_value("Email"))
        y -= lh

        c.drawString(x["col1"], y, "Occupation:")
        c.drawString(x["col2"], y, get_value("Occupation","________"))
        c.drawString(x["col3"], y, "Employer:")
        c.drawString(x["col4"], y, get_value("Employer","________"))
        y -= lh

        c.drawString(x["col1"], y, "Marital Status:")
        c.drawString(x["col2"], y, get_value("Marital Status","________"))
        y -= lh

        c.drawString(x["col1"], y, "Spouse (Last, First, Middle):")
        c.drawString(x["col2"], y, get_value("Spouse","________________"))
        c.drawString(x["col3"], y, "Maiden:")
        c.drawString(x["col4"], y, get_value("Spouse Maiden","________"))
        y -= lh

        c.drawString(x["col1"], y, "Emergency Contact:")
        c.drawString(x["col2"], y, get_value("Emergency Contact","________"))
        c.drawString(x["col3"], y, "Relationship:")
        c.drawString(x["col4"], y, get_value("Emergency Contact Relationship","________"))
        y -= lh

        c.drawString(x["col1"], y, "Emergency Contact Phone:")
        c.drawString(x["col2"], y, get_value("Emergency Contact Phone","(____)________"))
        y -= lh

        c.drawString(x["col1"], y, "If the Patient is a minor (under 18), provide parent/guardian info")
        y -= lh

        c.drawString(x["col1"], y, "Parent/Legal Guardian Name:")
        c.drawString(x["col2"], y, get_value("Parent/Guardian","________"))
        c.drawString(x["col3"], y, "Phone:")
        c.drawString(x["col4"], y, get_value("Parent Phone","(____)________"))
        y -= lh*2

        # ===== Insurance Information Section =====
        c.setFillColor(colors.HexColor("#003366"))
        c.rect(40, y - 10, width - 80, 20, fill=True, stroke=False)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(45, y - 5, "INSURANCE INFORMATION")

        y -= 35
        c.setFillColor(colors.black)
        c.setFont("Helvetica", 10)

        c.drawString(x["col1"], y, "Insurance Company:")
        c.drawString(x["col2"], y, get_value("Insurance Plan"))
        c.drawString(x["col3"], y, "ID#:")
        c.drawString(x["col4"], y, get_value("Insurance ID","________"))
        y -= lh

        c.drawString(x["col1"], y, "Plan:")
        c.drawString(x["col2"], y, get_value("Plan","________"))
        c.drawString(x["col3"], y, "Group:")
        c.drawString(x["col4"], y, get_value("Group","________"))
        y -= lh

        c.drawString(x["col1"], y, "Policy Holder Name:")
        c.drawString(x["col2"], y, get_value("Policy Holder Name","________"))
        c.drawString(x["col3"], y, "DOB:")
        c.drawString(x["col4"], y, get_value("Policy Holder DOB","________"))
        y -= lh

        c.drawString(x["col1"], y, "Policy Holder Employer:")
        c.drawString(x["col2"], y, get_value("Policy Holder Employer","________"))
        c.drawString(x["col3"], y, "Relationship:")
        c.drawString(x["col4"], y, get_value("Relationship to Insured"))
        y -= lh

        c.drawString(x["col1"], y, "Primary Care Physician:")
        c.drawString(x["col2"], y, get_value("Physician","________"))
        c.drawString(x["col3"], y, "PCP Phone:")
        c.drawString(x["col4"], y, get_value("Physician Phone","(____)________"))
        y -= lh

        c.drawString(x["col1"], y, "Preferred Pharmacy:")
        c.drawString(x["col2"], y, get_value("Pharmacy","________"))
        c.drawString(x["col3"], y, "Pharmacy Phone:")
        c.drawString(x["col4"], y, get_value("Pharmacy Phone","(____)________"))
        y -= lh*2

        # ===== Medical History Section =====
        c.setFillColor(colors.HexColor("#003366"))
        c.rect(40, y - 10, width - 80, 20, fill=True, stroke=False)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(45, y - 5, "MEDICAL HISTORY")

        y -= 35
        c.setFillColor(colors.black)
        c.setFont("Helvetica", 10)

        c.drawString(x["col1"], y, "Reason for Visit:")
        c.drawString(x["col2"], y, get_value("Reason","________________________________"))
        y -= lh

        c.drawString(x["col1"], y, "Current/Past Medical Problems:")
        y -= lh
        c.drawString(x["col1"], y, get_value("Medical Problems","__________________________________________________________________________________"))
        y -= lh
        c.drawString(x["col1"], y, "__________________________________________________________________________________")
        y -= lh

        c.drawString(x["col1"], y, "Current Medications, Dosage, Duration:")
        y -= lh
        c.drawString(x["col1"], y, get_value("Medications","__________________________________________________________________________________"))
        y -= lh
        c.drawString(x["col1"], y, "__________________________________________________________________________________")
        y -= lh

        c.drawString(x["col1"], y, "Allergies to Medications:")
        y -= lh
        c.drawString(x["col1"], y, get_value("Allergies","__________________________________________________________________________________"))
        y -= lh
        c.drawString(x["col1"], y, "__________________________________________________________________________________")
        y -= lh

        # Footer
        c.setFont("Helvetica", 8)
        c.drawString(width - 60, 30, "1/1")

        # Save PDF
        c.save()
        print(f"✅ Patient Registration Form generated: {filename}")

    generate_patient_registration_form("patient_registration_form.pdf")