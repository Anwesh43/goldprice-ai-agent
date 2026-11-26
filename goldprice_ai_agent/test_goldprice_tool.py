from tools.goldprice_tools import getPriceHistoryOfSymbol, getCaratPrices, getPrices, getSymbolPrice
from typing import Dict 
import json

def writeFile(fileName : str, data : Dict):
    with open(fileName, "w") as f:
        f.write(json.dumps(data))
    print(f"Writing data to {fileName}")

if __name__ == "__main__": 
    prices = getPrices()
    writeFile("test_prices.json", prices)
    if len(prices) > 0 and "symbol" in prices[0]:
        symbol = prices[0]["symbol"]
        writeFile(f"test_prices_{symbol}.json", getSymbolPrice(symbolId=symbol))
        #YYYY-MM-DD
        writeFile(f"test_price_history_{symbol}.json", getPriceHistoryOfSymbol(symboldId=symbol, fromDate="2024-11-30", toDate="2025-11-20"))
    writeFile("test_carat_inr.json", getCaratPrices(currency="INR"))
