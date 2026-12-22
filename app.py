from flask import Flask, jsonify, request

app = Flask(__name__)

# -------------------------------------------------------------
# HEALTH CHECK ENDPOINT
# Used by Kubernetes, AWS ALB, or monitoring tools (e.g. Datadog)
# -------------------------------------------------------------
@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "payment-calculator-api",
        "version": "1.0.0"
    }), 200

# -------------------------------------------------------------
# BUSINESS LOGIC: Calculate tax & final total
# Demonstrates data validation and standard error responses (400)
# -------------------------------------------------------------
@app.route('/api/calculate', methods=['POST'])
def calculate_tax():
    data = request.get_json()

    # Input validation: check if payload exists and contains required keys
    if not data or 'amount' not in data or 'tax_rate' not in data:
        return jsonify({
            "error": "Invalid input. 'amount' and 'tax_rate' are required."
        }), 400

    try:
        amount = float(data['amount'])
        tax_rate = float(data['tax_rate'])
    except (ValueError, TypeError):
        return jsonify({
            "error": "'amount' and 'tax_rate' must be valid numbers."
        }), 400

    if amount < 0 or tax_rate < 0:
        return jsonify({
            "error": "Values cannot be negative."
        }), 400

    tax_amount = round(amount * (tax_rate / 100), 2)
    total = round(amount + tax_amount, 2)

    return jsonify({
        "amount": amount,
        "tax_rate": tax_rate,
        "tax_amount": tax_amount,
        "total": total
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
