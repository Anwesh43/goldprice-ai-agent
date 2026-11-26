from services.base_http_client import BaseHTTPClient 
import os 
from dotenv import load_dotenv 
from typing import Dict 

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

    def _getPriceResult(self, response : Dict):
        results = []
        if "symbols" in response:
            results = response["symbols"]
        return results
    def getPrices(self):
        try:
            response = self.client.getCall("prices")
            return self._getPriceResult(response=response) 
        except Exception as e:
            return self._handleError(e)

    def getPrice(self, symbolId : str):
        try:
            qpParams = {
                "symbol": symbolId
            }
            response = self.client.getCall(f"prices", qpParams=qpParams)
            return self._getPriceResult(response=response) 
        except Exception as e:
            return self._handleError(e)

    def getPricesHistory(self, symbolId : str, fromDate : str, toDate : str):
        try:
            symbolMap = {
                "XAU": "XAU-USD-SPOT",
                "XAG": "XAG-USD-SPOT",
                "XPT": "XPT-USD-SPOT",
                "XPD": "XPD-USD-SPOT",
                "HG": "HG-USD-SPOT"
            }
            qpParams = {
                "from": fromDate, 
                "to": toDate, 
                "symbol": f"{symbolMap[symbolId]}" 
            }
            response = self.client.getCall("bars", qpParams=qpParams, headers = self.headers)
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

    def getFuturePrices(self, symbol : str):
        try:
            response = self.client.getCall(f"futures/{symbol}", headers=self.headers)
            return response
        except Exception as e:
            return self._handleError(e)
