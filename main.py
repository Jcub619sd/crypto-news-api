from flask import Flask, jsonify
import json

app = Flask(__name__)

# Load the sentiment data once at startup
with open("crypto_news_sentiment.json", "r", encoding="utf-8") as f:
    sentiment_data = json.load(f)

@app.route("/api/coins", methods=["GET"])
def get_all_coins():
    return jsonify(list(sentiment_data.keys()))

@app.route("/api/sentiment/<coin>", methods=["GET"])
def get_coin_sentiment(coin):
    coin = coin.lower()
    if coin in sentiment_data:
        return jsonify(sentiment_data[coin])
    else:
        return jsonify({"error": "Coin not found"}), 404

@app.route("/", methods=["GET"])
def home():
    return "Crypto News Sentiment API is running!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)