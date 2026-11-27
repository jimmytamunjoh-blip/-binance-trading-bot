
# BIGGY CRYPTO BOT

BOT_NAME = "Biggy Crypto Bot"

# Safety settings
DRY_RUN = True

# Trading markets
SPOT_ENABLED = True
FUTURES_ENABLED = False

# Starting configuration
EXCHANGE = "Binance"
STARTING_CAPITAL = 50

def main():
    print("Welcome to", BOT_NAME)
    print("Exchange:", EXCHANGE)
    print("Dry run mode:", DRY_RUN)
    print("Spot trading:", SPOT_ENABLED)
    print("Futures trading:", FUTURES_ENABLED)
    print("Bot initialized successfully!")

if __name__ == "__main__":
    main()

