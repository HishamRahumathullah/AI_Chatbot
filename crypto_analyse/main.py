import requests

def get_bitcoin_price():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        price = data['bitcoin']['usd']
        print(f"Current Bitcoin Price: ${price}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    get_bitcoin_price()
