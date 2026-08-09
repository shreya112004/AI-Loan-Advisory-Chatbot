from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({"message": "FinAssist AI Loan Advisory Backend is running"})

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "").lower()

    if "car loan" in question or "vehicle" in question:
        answer = """
Car Loan Information

• Minimum age: 21 years
• Maximum age: 65 years
• Salaried and self-employed applicants are eligible
• Minimum monthly income: ₹18,000 (salaried)
• Up to 90% financing for new cars
• Up to 75% financing for used cars
        """

    elif "home loan" in question or "house loan" in question:
        answer = """
Home Loan Information

• Minimum age: 21 years
• Maximum age at loan maturity: 60 years
• Applicant must be an Indian citizen
• Salaried applicants need at least 6 months of continuous employment
• Self-employed applicants need at least 2 years of business continuity
• Common documents: Aadhaar, PAN, salary slips, bank statements, and property documents
        """

    else:
        answer = "Please ask about home loans, car loans, eligibility, EMI, or required documents."

    return jsonify({
        "question": question,
        "answer": answer
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)