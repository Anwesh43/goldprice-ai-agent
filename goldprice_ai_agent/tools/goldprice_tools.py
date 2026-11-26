from services.goldprice_service import GoldPriceService 

goldpriceService = GoldPriceService()

def getPrices():
    print(f"Calling getPrices tool")
    return goldpriceService.getPrices()

def getSymbolPrice(symbolId : str):
    print(f"Calling getSymbolPrice tool {symbolId}")
    return goldpriceService.getPrice(symbolId=symbolId)

def getCaratPrices(currency : str = 'USD'):
    print(f"Calling getCaratPrices tool in {currency}")
    return goldpriceService.getCaratPrices(currency=currency)

def getPriceHistoryOfSymbol(symboldId : str, fromDate : str, toDate : str):
    print(f"Calling getPriceHistoryOfSymbol of {symboldId} from {fromDate} and to {toDate}")
    return goldpriceService.getPricesHistory(symbolId=symboldId, fromDate=fromDate, toDate=toDate)

def getFuturePrices(symbol : str):
    print(f"Calling getFuturePrices tool {symbol}")
    return goldpriceService.getFuturePrices(symbol=symbol)

def writeHTML(htmlStr : str, fileName : str):
    print(f"Calling writeHTML to {fileName}")
    with open(fileName, "w") as f:
        f.write(htmlStr)
    return {
        "status": "success",
        "message": f"Writing html to {fileName}"
    }

def getTools():
    tools = []
    tools.append(getPrices)
    tools.append(getSymbolPrice)
    tools.append(getCaratPrices)
    tools.append(getFuturePrices)
    tools.append(writeHTML)
    return tools 