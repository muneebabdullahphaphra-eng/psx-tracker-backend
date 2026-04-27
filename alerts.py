import time
import scraper
# import firebase_admin
# from firebase_admin import credentials, messaging

# NOTE: Uncomment and set up Firebase credentials to enable real push notifications
# cred = credentials.Certificate("path/to/serviceAccountKey.json")
# firebase_admin.initialize_app(cred)

WATCHLIST = [
    {"symbol": "DCR", "target_price": 10.0},
    {"symbol": "SYS", "target_price": 500.0}
]

def send_push_notification(symbol, current_price, target_price):
    """
    Sends a Firebase Push Notification when a target price is hit.
    """
    title = f"Price Alert: {symbol}"
    body = f"{symbol} has hit {current_price} (Target: {target_price})"
    
    print(f"\n[ALERT] {title} - {body}")
    
    # Example Firebase implementation:
    # message = messaging.Message(
    #     notification=messaging.Notification(title=title, body=body),
    #     topic="price_alerts"
    # )
    # messaging.send(message)

def monitor_prices():
    print("Starting background price monitor...")
    while True:
        for item in WATCHLIST:
            symbol = item["symbol"]
            target = item["target_price"]
            
            price_str = scraper.get_stock_price(symbol)
            try:
                # Remove commas and convert to float (e.g. "1,234.56" -> 1234.56)
                current_price = float(price_str.replace(',', ''))
                print(f"Monitoring {symbol}: Current {current_price}, Target {target}")
                
                if current_price >= target: # Or <= depending on alert logic
                    send_push_notification(symbol, current_price, target)
                    
            except ValueError:
                print(f"Could not parse price for {symbol}: {price_str}")
        
        # Wait 5 minutes before checking again (to avoid rate limiting)
        time.sleep(300)

if __name__ == "__main__":
    monitor_prices()
