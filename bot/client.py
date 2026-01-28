import logging
from binance.client import Client 
from binance.exceptions import BinanceAPIException, BinanceRequestException

logger = logging.getLogger(__name__)

class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str):
        # Initialize with testnet=True to tell the SDK we are not using real money
        self.client = Client(api_key, api_secret, testnet=True)
        
        # Explicitly set the base URL for the modern 2026 Demo environment
        self.client.FUTURES_URL = "https://demo-fapi.binance.com" 

    def place_order(self, **kwargs):
        try:
            logger.info(f"Placing order: {kwargs}")
            # The SDK maps this to the /fapi/v1/order endpoint
            response = self.client.futures_create_order(**kwargs)
            logger.info(f"Order response: {response}")
            return response
        except BinanceAPIException as e:
            logger.error(f"Binance API error: {e.message}")
            raise
        except BinanceRequestException as e:
            logger.error(f"Network error: {str(e)}")
            raise