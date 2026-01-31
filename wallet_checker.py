import requests

def check_eth_balance(address):
    url = f"https://api.blockcypher.com/v1/eth/main/addrs/{address}/balance"
    res = requests.get(url).json()
    balance = res.get("balance", 0) / 1e18
    return balance

if __name__ == "__main__":
    wallet = input("Enter ETH wallet address: ")
    bal = check_eth_balance(wallet)
    print(f"ETH Balance: {bal}")
