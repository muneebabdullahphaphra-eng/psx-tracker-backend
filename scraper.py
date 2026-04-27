import requests
from bs4 import BeautifulSoup
import time

def get_stock_price(symbol):
    """
    Scrape the live price of a given symbol from the PSX Data Portal.
    """
    url = f'https://dps.psx.com.pk/company/{symbol}'
    
    # We use a standard User-Agent so the request looks like a normal browser
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status() # Check for HTTP errors
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # NOTE: dps.psx.com.pk relies heavily on JavaScript. 
        # If the price elements are injected dynamically after the initial page load, 
        # BeautifulSoup alone won't see them. 
        # The class 'quote__close' is commonly used for the current price, but this may vary.
        price_element = soup.find('div', class_='quote__close')
        
        if price_element:
            return price_element.text.strip()
        else:
            return "Price element not found (site might be loading data dynamically via JS)."
            
    except requests.exceptions.RequestException as e:
        return f"Error fetching data: {e}"

if __name__ == "__main__":
    symbols_to_track = ['DCR', 'SYS']
    
    print("Starting PSX Price Scraper...")
    print("-" * 30)
    
    for symbol in symbols_to_track:
        price = get_stock_price(symbol)
        print(f"[{symbol}] Current Price: {price}")
        # Add a small delay between requests to avoid rate limiting
        time.sleep(1)
        
    print("-" * 30)
    print("Scraping completed.")
