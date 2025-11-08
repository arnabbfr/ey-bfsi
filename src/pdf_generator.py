from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def create_sanction_letter(customer_info, loan_details):
    file_name = f"sanction_letter_{customer_info['name']}.pdf"
    c = canvas.Canvas(file_name, pagesize=letter)
    width, height = letter

    c.drawString(100, height - 100, "Loan Sanction Letter")
    c.drawString(100, height - 150, f"Dear {customer_info['name']},")
    c.drawString(100, height - 200, "We are pleased to inform you that your loan has been sanctioned.")
    c.drawString(100, height - 250, f"Sanctioned Amount: ${loan_details['sanctioned_amount']}")
    c.drawString(100, height - 300, f"Interest Rate: {loan_details['interest_rate']}%")

    c.save()
    return file_name
