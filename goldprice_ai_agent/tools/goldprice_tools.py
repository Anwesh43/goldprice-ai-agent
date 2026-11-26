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

def getTools():
    tools = []
    tools.append(getPrices)
    tools.append(getSymbolPrice)
    tools.append(getCaratPrices)
    tools.append(getPriceHistoryOfSymbol)
    return tools 