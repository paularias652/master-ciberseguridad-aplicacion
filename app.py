from dotenv import load_dotenv
import os

load_dotenv()

secret = os.getenv("SECRET_KEY")


from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return "API de precios - usa /price/<ticker>"

@app.route("/price/<ticker>")
def get_price(ticker):

    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?interval=1d&range=1d"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return jsonify({"error": "No se pudo obtener datos"}), 400

    data = response.json()

    try:
        result = data["chart"]["result"][0]
        price = result["meta"]["regularMarketPrice"]
        name = result["meta"]["symbol"]

        return jsonify({
            "ticker": name,
            "price": price
        })
    except:
        return jsonify({"error": "Ticker inválido"}), 400


if __name__ == "__main__":
    app.run(debug=True)
