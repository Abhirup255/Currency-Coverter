from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)  # This allows cross-origin requests from your HTML file

def fetch_conversion_factor(source, target):
    url = f"https://api.frankfurter.app/latest?from={source}&to={target}"
    response = requests.get(url).json()
    
    # Optional: print response for debugging
    print("Frankfurter API response:", response)

    if "rates" in response and target in response["rates"]:
        return response["rates"][target]
    else:
        return None

@app.route("/", methods=["POST"])
def index():
    try:
        data = request.get_json()
        source_currency = data['queryResult']['parameters']['unit-currency']['currency']
        amount = data['queryResult']['parameters']['unit-currency']['amount']
        target_currency = data['queryResult']['parameters']['currency-name']

        cf = fetch_conversion_factor(source_currency, target_currency)

        if cf is not None:
            final_amount = round(amount * cf, 2)
            response_text = f"{amount} {source_currency} is {final_amount} {target_currency}"
        else:
            response_text = "Sorry, I couldn't fetch the conversion rate at the moment."

        return jsonify({'fulfillmentText': response_text})

    except Exception as e:
        print("Error:", e)
        return jsonify({'fulfillmentText': "Oops! Something went wrong while processing your request."})

if __name__ == "__main__":
    app.run(debug=True)
