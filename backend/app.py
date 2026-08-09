from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "").lower().strip()

    # ---------------- CAR LOAN ----------------
    if "car loan" in question or "vehicle" in question:
        answer = {
            "Loan Type": "Car Loan",
            "Minimum Age": "21 years",
            "Maximum Age": "65 years",
            "Eligible Applicants": "Salaried and Self-employed",
            "Minimum Income": {
                "Salaried": "₹18,000 per month",
                "Self-employed": "₹30,000 per month"
            },
            "Financing": {
                "New Car": "Up to 90% of on-road price",
                "Used Car": "Up to 75% of valuation amount"
            },
            "Required Documents": [
                "Aadhaar Card",
                "PAN Card",
                "Address Proof",
                "Salary Slips / Income Proof",
                "Bank Statements",
                "Vehicle Quotation / RC (for used car)"
            ]
        }

    # ---------------- HOME LOAN ----------------
    elif "home loan" in question or "house loan" in question:
        answer = {
            "Loan Type": "Home Loan",
            "Minimum Age": "21 years",
            "Maximum Age at Maturity": "60 years",
            "Citizenship": "Indian Citizen Required",
            "Employment Requirement": {
                "Salaried": "Minimum 6 months continuous employment",
                "Self-employed": "Minimum 2 years business continuity"
            },
            "Required Documents": [
                "Aadhaar Card / Passport / Voter ID",
                "PAN Card",
                "Address Proof",
                "Last 3–6 months Salary Slips",
                "Last 6 months Bank Statements",
                "Property Documents",
                "Passport-size Photographs"
            ]
        }

    # ---------------- EMI ----------------
    elif "emi" in question:
        answer = {
            "EMI Information": "EMI depends on Loan Amount, Interest Rate, and Loan Tenure.",
            "Formula": "EMI = [P × R × (1+R)^N] / [(1+R)^N − 1]",
            "Example": {
                "Loan Amount": "₹5,00,000",
                "Interest Rate": "10% per annum",
                "Tenure": "5 years",
                "Approx EMI": "₹10,624 per month"
            }
        }

    # ---------------- DEFAULT ----------------
    else:
        answer = {
            "Supported Questions": [
                "Home loan eligibility",
                "Home loan required documents",
                "Car loan eligibility",
                "Car loan required documents",
                "EMI calculation",
                "Loan policy rules"
            ],
            "Example Queries": [
                "What documents are required for a home loan?",
                "Car loan eligibility criteria",
                "Calculate EMI for ₹5 lakh loan"
            ]
        }

    return jsonify({
        "question": question,
        "answer": answer
    })

if __name__ == "__main__":
    app.run(debug=True)