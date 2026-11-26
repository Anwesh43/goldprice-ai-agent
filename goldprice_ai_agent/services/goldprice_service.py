from services.base_http_client import BaseHTTPClient 
import os 
from dotenv import load_dotenv 

load_dotenv()

class GoldPriceService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["GOLDPRICE_BASE_URL"])
        self.headers = {
            "Authorization": f"Bearer {os.environ["GOLDPRICE_API_KEY"]}"
        }

    def _handleError(self, e):
        print("Error", str(e))
        return {
            "status": "error", 
            "message": str(e)
        }
    def getPrices(self):
        try:
            response = self.client.getCall("prices")
            return response 
        except Exception as e:
            return self._handleError(e)

    def getPrice(self, symbolId : str):
        try:
            response = self.client.getCall(f"prices/{symbolId}")
            return response
        except Exception as e:
            return self._handleError(e)

    def getPricesHistory(self, symbolId : str, fromDate : str, toDate : str):
        try:
            qpParams = {
                "from": fromDate, 
                "to": toDate, 
                "symbol": symbolId 
            }
            response = self.client.getCall("history", qpParams=qpParams, headers = self.headers)
            return response
        except Exception as e:
            return self._handleError(e)

    def getCaratPrices(self, currency: str = 'USD'):
        try:
            qpParams = {
                "currency": currency
            }
            response = self.client.getCall("carat", qpParams=qpParams)
            return response
        except Exception as e:
            return self._handleError(e)