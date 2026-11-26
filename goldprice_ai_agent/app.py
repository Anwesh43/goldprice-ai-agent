import sys 
import asyncio 
from agents.gp_agent import analyseMetalPrices

if __name__ == "__main__" and len(sys.argv) > 1:
    prompt = " ".join(sys.argv[1:])
    asyncio.run(analyseMetalPrices(prompt=prompt))