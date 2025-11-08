from fastapi import FastAPI, HTTPException
import json
from pathlib import Path

app = FastAPI()

# Build a path to the data file relative to this script's location
DATA_FILE = Path(__file__).parent.parent / "data" / "customer_data.json"

# Load synthetic customer data
with open(DATA_FILE, "r") as f:
    customer_data = json.load(f)

@app.get("/crm/{customer_id}")
def get_customer_details(customer_id: str):
    if customer_id in customer_data:
        return customer_data[customer_id]
    raise HTTPException(status_code=404, detail="Customer not found")

@app.get("/credit_bureau/{customer_id}")
def get_credit_score(customer_id: str):
    if customer_id in customer_data:
        return {"customer_id": customer_id, "credit_score": customer_data[customer_id]["credit_score"]}
    raise HTTPException(status_code=404, detail="Customer not found")

@app.get("/offer_mart/{customer_id}")
def get_offers(customer_id: str):
    # This is a placeholder for a potential offer mart
    return {"offers": ["Personal Loan", "Home Loan"]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
