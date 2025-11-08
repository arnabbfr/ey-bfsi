import requests
import json
from pdf_generator import create_sanction_letter

class MasterAgent:
    def __init__(self):
        self.sales_agent = SalesAgent()
        self.verification_agent = VerificationAgent()
        self.underwriting_agent = UnderwritingAgent()
        self.sanction_generator_agent = SanctionGeneratorAgent()
        self.log = []

    def process_request(self, customer_id):
        self.log.append("Master Agent: Starting process for customer ID " + customer_id)

        # 1. Sales Agent: Verify user and get basic details
        self.log.append("Master Agent: Handing over to Sales Agent")
        customer_info = self.sales_agent.verify_customer(customer_id)
        if not customer_info:
            self.log.append("Sales Agent: Customer not found.")
            return "Customer not found. Please check the customer ID."

        # 2. Verification Agent: Check credit score
        self.log.append("Master Agent: Handing over to Verification Agent")
        credit_score = self.verification_agent.check_credit_score(customer_id)
        if credit_score < 700:
            self.log.append("Verification Agent: Low credit score.")
            return "Your credit score is too low for a loan."

        # 3. Underwriting Agent: Underwrite the loan
        self.log.append("Master Agent: Handing over to Underwriting Agent")
        loan_details = self.underwriting_agent.underwrite(customer_info)

        # 4. Sanction Generator Agent: Generate sanction letter
        self.log.append("Master Agent: Handing over to Sanction Generator Agent")
        pdf_path = self.sanction_generator_agent.generate_letter(customer_info, loan_details)

        self.log.append("Master Agent: Process complete.")
        print("\nExecution Log:")
        for entry in self.log:
            print(entry)

        return f"Congratulations! Your loan has been sanctioned. You can download the sanction letter here: {pdf_path}"

class SalesAgent:
    def verify_customer(self, customer_id):
        response = requests.get(f"http://127.0.0.1:8000/crm/{customer_id}")
        if response.status_code == 200:
            return response.json()
        return None

class VerificationAgent:
    def check_credit_score(self, customer_id):
        response = requests.get(f"http://127.0.0.1:8000/credit_bureau/{customer_id}")
        if response.status_code == 200:
            return response.json().get("credit_score")
        return 0

class UnderwritingAgent:
    def underwrite(self, customer_info):
        # In a real scenario, this would involve complex logic.
        # Here, we'll use a simple rule based on income.
        if customer_info.get("annual_income", 0) > 50000:
            return {"sanctioned_amount": 100000, "interest_rate": 8.5}
        else:
            return {"sanctioned_amount": 50000, "interest_rate": 9.5}

class SanctionGeneratorAgent:
    def generate_letter(self, customer_info, loan_details):
        return create_sanction_letter(customer_info, loan_details)
