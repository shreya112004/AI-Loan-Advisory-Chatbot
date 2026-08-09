import os
os.environ["HF_HUB_DISABLE_XET"] = "1"

from flask import Flask, request, jsonify
from flask_cors import CORS
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

app = Flask(__name__)
CORS(app)

# Embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/paraphrase-MiniLM-L3-v2"
)

# Load vector DB
db = FAISS.load_local(
    "loan_vector_db",
    embeddings,
    allow_dangerous_deserialization=True
)

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "")
    q = question.lower()

    docs = db.similarity_search(question, k=3)
    context = "\n\n".join([d.page_content for d in docs])

    # Car loan
    if "car" in q or "vehicle" in q:
        answer = f"""
🚗 **Car Loan Information**

**Eligibility**
• Minimum age: 21 years
• Maximum age: 65 years
• Salaried and self-employed applicants are eligible

**Income Requirements**
• Salaried: ₹18,000/month
• Self-employed: ₹30,000/month

**Financing**
• Up to 90% of the on-road price for new cars
• Up to 75% for used cars

**Documents Required**
1. Aadhaar Card
2. PAN Card
3. Address proof
4. Salary slips / income proof
5. Bank statements
6. Vehicle quotation or RC

---
**Policy Reference:**
{context[:600]}
"""

    # Personal loan
    elif "personal" in q:
        answer = f"""
💳 **Personal Loan Information**

**Eligibility**
• Minimum age: 21 years
• Maximum age: 58 years
• Stable source of income required

**Documents Required**
1. Aadhaar / PAN Card
2. Address proof
3. Salary slips or income proof
4. Bank statements
5. Passport-size photographs

---
**Policy Reference:**
{context[:600]}
"""

    # Home loan (default)
    else:
        answer = f"""
🏠 **Home Loan Information**

**Eligibility**
• Minimum age: 21 years
• Maximum age at loan maturity: 60 years
• Applicant must be an Indian citizen
• Salaried applicants need at least 6 months of continuous employment
• Self-employed applicants need at least 2 years of business continuity

**Documents Required**
1. Aadhaar Card / Passport / Voter ID
2. PAN Card
3. Address proof
4. Salary slips (3–6 months)
5. Bank statements (6 months)
6. Property documents
7. Passport-size photographs

---
**Policy Reference:**
{context[:600]}
"""

    return jsonify({
        "question": question,
        "answer": answer
    })

if __name__ == "__main__":
    app.run(debug=True)