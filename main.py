import argparse
import os
import requests
from dotenv import load_dotenv


def get_api_key(cli_key):
    if cli_key:
        return cli_key
    
    load_dotenv()
    return os.getenv("API_KEY")

def convert_currency(api_key, from_currency, to_currency, amount):
    url = (
        f"https://v6.exchangerate-api.com/v6/"
        f"{api_key}/pair/{from_currency}/{to_currency}/{amount}"
    )
    
    response = requests.get(url)
    data = response.json()
    
    if data["result"] != "success":
        print("Error fetching exchange rate.")
        return
    
    print(
        f"{amount} {from_currency} = "
        f"{data['conversion_result']} {to_currency}"
    )
    
    
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--key")
    parser.add_argument("from_currency")
    parser.add_argument("to_currency")
    parser.add_argument("amount", type=float)

    args = parser.parse_args()
    
    api_key = get_api_key(args.key)
    
    if not api_key:
        print("No API key provided")
        return 
    
    convert_currency(
        api_key,
        args.from_currency,
        args.to_currency,
        args.amount,
    )
    
if __name__ == "__main__":
    main()    
        