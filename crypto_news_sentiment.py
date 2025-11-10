import requests
from bs4 import BeautifulSoup
from textblob import TextBlob
import json
import time

# List of top 30 coins (symbol: name)
coins = [
    ("bitcoin", "Bitcoin"), ("ethereum", "Ethereum"), ("tether", "Tether"), ("bnb", "BNB"),
    ("solana", "Solana"), ("xrp", "XRP"), ("usd-coin", "USD Coin"), ("dogecoin", "Dogecoin"),
    ("cardano", "Cardano"), ("tron", "TRON"), ("toncoin", "Toncoin"), ("avalanche", "Avalanche"),
    ("shiba-inu", "Shiba Inu"), ("polkadot", "Polkadot"), ("wrapped-bitcoin", "Wrapped Bitcoin"),
    ("bitcoin-cash", "Bitcoin Cash"), ("litecoin", "Litecoin"), ("dai", "Dai"),
    ("chainlink", "Chainlink"), ("uniswap", "Uniswap"), ("polygon", "Polygon"),
    ("internet-computer", "Internet Computer"), ("leo-token", "LEO Token"), ("stellar", "Stellar"),
    ("okb", "OKB"), ("monero", "Monero"), ("ethereum-classic", "Ethereum Classic"),
    ("filecoin", "Filecoin"), ("cosmos", "Cosmos"), ("maker", "Maker"), ("mantle", "Mantle")
]

def fetch_coindesk_headlines(coin_name):
    url = f"https://www.coindesk.com/tag/{coin_name.replace(' ', '-').lower()}/"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")
    headlines = [a.text.strip() for a in soup.find_all("a", class_="headline")]
    return headlines[:5]  # Limit to 5 headlines per coin

def fetch_cointelegraph_headlines(coin_name):
    url = f"https://cointelegraph.com/tags/{coin_name.replace(' ', '-').lower()}"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")
    headlines = [h2.text.strip() for h2 in soup.find_all("span", class_="post-card-inline__title")]
    return headlines[:5]

def analyze_sentiment(headline):
    blob = TextBlob(headline)
    polarity = blob.sentiment.polarity
    if polarity > 0.1:
        return "positive"
    elif polarity < -0.1:
        return "negative"
    else:
        return "neutral"

results = {}

for symbol, name in coins:
    print(f"Gathering news for {name}...")
    headlines = []
    try:
        headlines += fetch_coindesk_headlines(name)
    except Exception as e:
        print(f"  Could not fetch from CoinDesk: {e}")
    try:
        headlines += fetch_cointelegraph_headlines(name)
    except Exception as e:
        print(f"  Could not fetch from CoinTelegraph: {e}")
    headlines = list(set(headlines))  # Remove duplicates

    sentiment_results = []
    for headline in headlines:
        sentiment = analyze_sentiment(headline)
        sentiment_results.append({"headline": headline, "sentiment": sentiment})
    results[symbol] = sentiment_results
    time.sleep(1)  # Be polite to the servers

with open("crypto_news_sentiment.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print("Done! Results saved to crypto_news_sentiment.json")