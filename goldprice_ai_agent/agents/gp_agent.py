from pydantic_ai import Agent 
from tools.goldprice_tools import getTools 
from prompts.gp_prompt import SYSTEM_PROMPT
from dotenv import load_dotnev 

load_dotnev()

agent = Agent(
    model = 'openai:gpt-5.2',
    tools = getTools(),
    system_prompt = SYSTEM_PROMPT
)

async def analyseMetalPrices(prompt : str):
    async with agent.run_stream(prompt) as result:
        async for token in result.stream_text(delta=True):
            print(token, end = '')