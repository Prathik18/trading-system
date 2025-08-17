from src.connector.binance_connector import get_account_info

if __name__ == "__main__":
    info = get_account_info()
    if info:
        print("Account Balances:")
        for asset in info['balances']:
            free = float(asset['free'])
            locked = float(asset['locked'])
            if free > 0 or locked > 0:
                print(f"{asset['asset']}: Free={free}, Locked={locked}")